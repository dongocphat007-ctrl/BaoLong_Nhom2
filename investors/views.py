"""Views for investor relations portal with 5 sections and dynamic year filters."""

from django.shortcuts import render
from investors.models import InvestorDocument


SECTIONS = [
    ("section-1", "bctc", "BÁO CÁO TÀI CHÍNH"),
    ("section-2", "bctn", "BÁO CÁO THƯỜNG NIÊN"),
    ("section-3", "co-dong", "THÔNG TIN CỔ ĐÔNG"),
    ("section-4", "qtrr", "BÁO CÁO QUẢN TRỊ RỦI RO"),
    ("section-5", "dieu-le", "ĐIỀU LỆ"),
]


def investor_list(request):
    """Display 5 investor sections with per-page ?year= and ?category= filtering."""
    selected_year = request.GET.get("year", "").strip()
    selected_category = request.GET.get("category", "").strip()

    all_docs = InvestorDocument.objects.all()
    available_years = sorted({doc.year for doc in all_docs}, reverse=True)

    section_blocks = []
    for anchor_id, code, label in SECTIONS:
        docs = all_docs.filter(category=code)
        if selected_year.isdigit() and (not selected_category or selected_category == code):
            docs = docs.filter(year=int(selected_year))
        section_blocks.append(
            {
                "anchor": anchor_id,
                "code": code,
                "label": label,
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

