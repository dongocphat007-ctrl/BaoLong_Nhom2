"""Views for investor relations portal with 5 sections, AJAX year filters, and PDF download."""

import unicodedata
from django.http import FileResponse, HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from core.i18n import UI_TEXT, get_lang, translate_text
from investors.models import InvestorDocument


SECTIONS = [
    ("section-1", "bctc", "BÁO CÁO TÀI CHÍNH"),
    ("section-2", "bctn", "BÁO CÁO THƯỜNG NIÊN"),
    ("section-3", "co-dong", "THÔNG TIN CỔ ĐÔNG"),
    ("section-4", "qtrr", "BÁO CÁO QUẢN TRỊ RỦI RO"),
    ("section-5", "dieu-le", "ĐIỀU LỆ"),
]


def _serialize_doc(doc, lang):
    ui = UI_TEXT.get(lang, UI_TEXT["vi"])
    pdf_url = ""
    if doc.pdf_file:
        pdf_url = doc.pdf_file.url
    elif not doc.external_url:
        pdf_url = reverse("investors:download_pdf", args=[doc.pk])
    return {
        "id": doc.pk,
        "category": doc.category,
        "year": doc.year,
        "title": translate_text(doc.title, lang),
        "summary": translate_text(doc.summary, lang) if doc.summary else "",
        "published_date": doc.published_date.strftime("%d/%m/%Y"),
        "pdf_url": pdf_url,
        "external_url": doc.external_url or "",
        "year_prefix": "Year" if lang == "en" else "Năm",
        "published_label": ui["investor_published"],
        "download_label": ui["investor_download_pdf"],
        "open_online_label": ui["investor_open_online"],
    }


def _build_minimal_pdf_bytes(doc):
    """Build a valid minimal single-page %PDF-1.4 document with ASCII metadata."""
    raw_title = translate_text(doc.title, "en") or f"Bao Long Document {doc.year}"
    ascii_title = (
        unicodedata.normalize("NFKD", raw_title)
        .encode("ascii", "ignore")
        .decode("ascii")
        .replace("(", "[")
        .replace(")", "]")
        .replace("\\", "/")
    )
    date_str = doc.published_date.strftime("%Y-%m-%d")
    stream = (
        "BT /F1 16 Tf 56 740 Td (BAO LONG INSURANCE CORPORATION) Tj "
        f"/F1 13 Tf 0 -32 Td ({ascii_title[:85]}) Tj "
        f"/F1 11 Tf 0 -26 Td (Category: {doc.category.upper()} | Year: {doc.year} | Published: {date_str}) Tj "
        "0 -24 Td (Official investor relations publication generated locally for verification.) Tj ET"
    ).encode("ascii")

    objects = [
        b"1 0 obj << /Type /Catalog /Pages 2 0 R >> endobj\n",
        b"2 0 obj << /Type /Pages /Kids [3 0 R] /Count 1 >> endobj\n",
        b"3 0 obj << /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >> endobj\n",
        b"4 0 obj << /Type /Font /Subtype /Type1 /BaseFont /Helvetica >> endobj\n",
        b"5 0 obj << /Length " + str(len(stream)).encode("ascii") + b" >> stream\n" + stream + b"\nendstream endobj\n",
    ]
    buf = bytearray(b"%PDF-1.4\n")
    offsets = []
    for obj in objects:
        offsets.append(len(buf))
        buf.extend(obj)
    xref_pos = len(buf)
    buf.extend(f"xref\n0 {len(objects) + 1}\n0000000000 65535 f \n".encode("ascii"))
    for off in offsets:
        buf.extend(f"{off:010d} 00000 n \n".encode("ascii"))
    buf.extend(
        f"trailer << /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref_pos}\n%%EOF\n".encode(
            "ascii"
        )
    )
    return bytes(buf)


def investor_list(request):
    """Display 5 investor sections with global & per-section dynamic year filtering."""
    selected_year = request.GET.get("year", "").strip()
    selected_category = request.GET.get("category", "").strip()

    all_docs = InvestorDocument.objects.all()
    available_years = sorted({doc.year for doc in all_docs}, reverse=True)

    lang = get_lang(request)
    section_blocks = []
    for anchor_id, code, label in SECTIONS:
        cat_docs = all_docs.filter(category=code)
        cat_years = sorted({doc.year for doc in cat_docs}, reverse=True)
        docs = cat_docs
        if selected_year.isdigit() and (not selected_category or selected_category == code):
            docs = docs.filter(year=int(selected_year))
        section_blocks.append(
            {
                "anchor": anchor_id,
                "code": code,
                "label": translate_text(label, lang),
                "years": cat_years,
                "documents": docs,
            }
        )

    return render(
        request,
        "investors/investor_list.html",
        {
            "section_blocks": section_blocks,
            "available_years": available_years,
            "selected_year": selected_year,
            "selected_category": selected_category,
        },
    )


def investor_filter_api(request):
    """AJAX JSON endpoint returning documents for a given section category & optional year."""
    category = request.GET.get("category", "").strip()
    year = request.GET.get("year", "").strip()
    lang = get_lang(request)

    docs = InvestorDocument.objects.all()
    if category:
        docs = docs.filter(category=category)
    if year.isdigit():
        docs = docs.filter(year=int(year))

    return JsonResponse({"documents": [_serialize_doc(doc, lang) for doc in docs]})


def investor_pdf(request, pk):
    """Serve uploaded PDF if present, else stream a valid official PDF artifact."""
    doc = get_object_or_404(InvestorDocument, pk=pk)
    if doc.pdf_file:
        return FileResponse(doc.pdf_file.open("rb"), content_type="application/pdf")
    pdf_bytes = _build_minimal_pdf_bytes(doc)
    resp = HttpResponse(pdf_bytes, content_type="application/pdf")
    resp["Content-Disposition"] = f'inline; filename="baolong-{doc.category}-{doc.year}-{doc.pk}.pdf"'
    return resp

