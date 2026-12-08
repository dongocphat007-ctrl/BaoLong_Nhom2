"""Views and JSON cascading ward API for branch network."""

from django.http import JsonResponse
from django.shortcuts import render
from core.i18n import get_lang, translate_text
from network.models import Branch, Province, Ward


def network_list(request):
    """Display filterable 25-province branch network and embedded Google Map."""
    provinces = Province.objects.filter(branches__isnull=False).distinct()
    province_id = request.GET.get("province", "").strip()
    ward_id = request.GET.get("ward", "").strip()

    branches = Branch.objects.select_related("province", "ward").all()
    wards = Ward.objects.none()

    if province_id.isdigit():
        branches = branches.filter(province_id=int(province_id))
        wards = Ward.objects.filter(province_id=int(province_id))
        if ward_id.isdigit():
            branches = branches.filter(ward_id=int(ward_id))

    map_branch = (
        branches.first()
        or Branch.objects.filter(is_headquarters=True).first()
        or Branch.objects.first()
    )

    return render(
        request,
        "network/network_list.html",
        {
            "provinces": provinces,
            "wards": wards,
            "branches": branches,
            "map_branch": map_branch,
            "total_branches_count": Branch.objects.count(),
            "selected_province": province_id,
            "selected_ward": ward_id,
        },
    )


def wards_api(request):
    """Return wards belonging to ?province=<id> as JSON for cascading selects."""
    province_id = request.GET.get("province", "").strip()
    if not province_id.isdigit():
        return JsonResponse({"wards": []})
    lang = get_lang(request)
    wards = [
        {"id": w["id"], "name": translate_text(w["name"], lang)}
        for w in Ward.objects.filter(province_id=int(province_id)).values("id", "name")
    ]
    return JsonResponse({"wards": wards})

