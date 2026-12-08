"""Views for claims overview, category guides, document downloads, and online claim requests."""

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import FileResponse, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET

from claims.documents import (
    build_claim_form_docx_bytes,
    build_claim_guide_pdf_bytes,
    safe_download_slug,
)
from claims.forms import ClaimRequestForm
from claims.models import ClaimFormFile, ClaimGuide
from claims.verification import (
    build_verification_context,
    ensure_smart_challenge,
    get_verification_provider,
)
from core.i18n import get_lang, localize_form, pick

LEGACY_GUIDE_SLUGS = {
    "bao-hiem-xe-co-gioi-1": "xe-co-gioi",
    "bao-hiem-xe-co-gioi": "xe-co-gioi",
    "boi-thuong-bao-hiem-suc-khoe-du-lich": "suc-khoe-du-lich",
}


def _send_claim_confirmation_email(claim_req, lang):
    """Send safe confirmation email to customer (and CSKH copy) without failing on dev console backend."""
    subject = pick(
        lang,
        f"[Bảo Long] Tiếp nhận yêu cầu bồi thường {claim_req.claim_code}",
        f"[Bao Long] Claim Request Received: {claim_req.claim_code}",
    )
    body = pick(
        lang,
        (
            f"Kính chào {claim_req.full_name},\n\n"
            f"Bảo hiểm Bảo Long đã tiếp nhận yêu cầu bồi thường trực tuyến của Quý khách.\n"
            f"- Mã hồ sơ: {claim_req.claim_code}\n"
            f"- Tiêu đề: {claim_req.title}\n"
            f"- Hotline hỗ trợ 24/7: 1900 545517\n\n"
            "Quý khách có thể tra cứu tiến độ xử lý tại cổng Tra cứu tiến độ bồi thường."
        ),
        (
            f"Dear {claim_req.full_name},\n\n"
            f"Bao Long Insurance has received your online claim request.\n"
            f"- Reference Code: {claim_req.claim_code}\n"
            f"- Subject: {claim_req.title}\n"
            f"- 24/7 Emergency Hotline: 1900 545517\n\n"
            "You may track claim progress anytime via our Claim Status Portal."
        ),
    )
    recipients = [claim_req.email]
    cskh = getattr(settings, "CLAIMS_NOTIFICATION_EMAIL", "")
    if cskh and cskh not in recipients:
        recipients.append(cskh)
    send_mail(
        subject,
        body,
        getattr(settings, "DEFAULT_FROM_EMAIL", "no-reply@baohiembaolong.vn"),
        recipients,
        fail_silently=True,
    )


def _handle_claim_form(request, redirect_url):
    """Shared POST/GET helper for claim submission form with anti-bot verification."""
    lang = get_lang(request)
    provider = get_verification_provider()
    challenge = ensure_smart_challenge(request.session)

    if request.method == "POST":
        external_token = (
            request.POST.get("cf-turnstile-response")
            or request.POST.get("g-recaptcha-response")
            or ""
        )
        form = ClaimRequestForm(
            request.POST,
            request.FILES,
            expected_answer=challenge["answer"],
            verify_provider=provider,
            external_token=external_token,
            remote_ip=request.META.get("REMOTE_ADDR"),
        )
        if form.is_valid():
            claim_req = form.save()
            _send_claim_confirmation_email(claim_req, lang)
            ensure_smart_challenge(request.session, force_new=True)
            messages.success(
                request,
                pick(
                    lang,
                    f"Đã tiếp nhận yêu cầu bồi thường! Mã hồ sơ của bạn là: {claim_req.claim_code}",
                    f"Your claim request has been received! Reference code: {claim_req.claim_code}",
                ),
            )
            return form, redirect(redirect_url), build_verification_context(request)

        # Rotate challenge after an incorrect verification submission so stale answers cannot be reused.
        if form.errors.get("verification_code"):
            ensure_smart_challenge(request.session, force_new=True)
        localize_form(form, lang)
    else:
        form = localize_form(ClaimRequestForm(), lang)

    return form, None, build_verification_context(request)


def overview(request):
    """Render claims overview page with 5 insurance categories and request form."""
    guides = ClaimGuide.objects.prefetch_related("form_files").all()
    form, response, verify_ctx = _handle_claim_form(request, "claims:overview")
    if response:
        return response
    return render(
        request,
        "claims/overview.html",
        {"guides": guides, "form": form, **verify_ctx},
    )


def guide_detail(request, slug):
    """Render detailed claim guide, checklists, downloadable templates, and request form."""
    canonical_slug = LEGACY_GUIDE_SLUGS.get(slug)
    if canonical_slug:
        return redirect("claims:guide_detail", slug=canonical_slug, permanent=True)

    guide = get_object_or_404(ClaimGuide, slug=slug)
    guides = ClaimGuide.objects.all()
    form, response, verify_ctx = _handle_claim_form(request, guide.get_absolute_url())
    if response:
        return response
    return render(
        request,
        "claims/guide_detail.html",
        {
            "guide": guide,
            "guides": guides,
            "form_files": guide.form_files.all(),
            "form": form,
            **verify_ctx,
        },
    )


@require_GET
def download_guide_pdf(request, slug, kind):
    """Serve uploaded guide PDF or generate a valid official PDF artifact (HTTP 200)."""
    guide = get_object_or_404(ClaimGuide, slug=slug)
    if kind == "process" and guide.process_pdf:
        return FileResponse(guide.process_pdf.open("rb"), content_type="application/pdf")
    if kind == "checklist" and guide.checklist_pdf:
        return FileResponse(guide.checklist_pdf.open("rb"), content_type="application/pdf")

    pdf_bytes = build_claim_guide_pdf_bytes(guide, kind=kind)
    suffix = "quy-trinh" if kind == "process" else "danh-muc-hsbt"
    resp = HttpResponse(pdf_bytes, content_type="application/pdf")
    resp["Content-Disposition"] = f'inline; filename="baolong-{guide.slug}-{suffix}.pdf"'
    return resp


@require_GET
def download_form_file(request, pk):
    """Serve uploaded claim form template or generate a valid OOXML .docx download."""
    form_file = get_object_or_404(ClaimFormFile.objects.select_related("guide"), pk=pk)
    if form_file.doc_file:
        return FileResponse(form_file.doc_file.open("rb"), as_attachment=True)

    docx_bytes = build_claim_form_docx_bytes(form_file)
    clean_code = safe_download_slug(form_file.form_code)
    resp = HttpResponse(
        docx_bytes,
        content_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )
    resp["Content-Disposition"] = f'attachment; filename="baolong-{clean_code}.docx"'
    return resp


@require_GET
def refresh_verification(request):
    """Refresh session verification challenge via AJAX without reloading form fields."""
    challenge = ensure_smart_challenge(request.session, force_new=True)
    return JsonResponse({"question": challenge["question"]})
