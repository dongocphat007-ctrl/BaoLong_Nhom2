"""Views for claims overview, category guides, and online claim requests."""

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from claims.forms import ClaimRequestForm
from claims.models import ClaimGuide


def _handle_claim_form(request, redirect_url):
    """Shared POST/GET helper for claim submission form."""
    if request.method == "POST":
        form = ClaimRequestForm(request.POST, request.FILES)
        if form.is_valid():
            claim_req = form.save()
            messages.success(
                request,
                f"Đã tiếp nhận yêu cầu bồi thường! Mã hồ sơ của bạn là: {claim_req.claim_code}",
            )
            return form, redirect(redirect_url)
    else:
        form = ClaimRequestForm()
    return form, None


def overview(request):
    """Render claims overview page with 5 insurance categories and request form."""
    guides = ClaimGuide.objects.prefetch_related("form_files").all()
    form, response = _handle_claim_form(request, "claims:overview")
    if response:
        return response
    return render(request, "claims/overview.html", {"guides": guides, "form": form})


def guide_detail(request, slug):
    """Render detailed claim guide, checklists, downloadable templates, and request form."""
    guide = get_object_or_404(ClaimGuide, slug=slug)
    guides = ClaimGuide.objects.all()
    form, response = _handle_claim_form(request, guide.get_absolute_url())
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
        },
    )

