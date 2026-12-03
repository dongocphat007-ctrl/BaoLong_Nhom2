"""Views and JSON cascading ward API for branch network."""

from django.http import JsonResponse
from django.shortcuts import render
from network.models import Branch, Province, Ward


def network_list(request):
    """Display filterable branch network and map links."""
    provinces = Province.objects.all()
    province_id = request.GET.get("province", "").strip()
    ward_id = request.GET.get("ward", "").strip()

    branches = Branch.objects.select_related("province", "ward").all()
    wards = Ward.objects.none()

    if province_id.isdigit():
        branches = branches.filter(province_id=int(province_id))
        wards = Ward.objects.filter(province_id=int(province_id))
        if ward_id.isdigit():
            branches = branches.filter(ward_id=int(ward_id))

    return render(
        request,
        "network/network_list.html",
        {
            "provinces": provinces,
            "wards": wards,
            "branches": branches,
            "selected_province": province_id,
            "selected_ward": ward_id,
        },
    )


def wards_api(request):
    """Return wards belonging to ?province=<id> as JSON for cascading selects."""
    province_id = request.GET.get("province", "").strip()
    if not province_id.isdigit():
        return JsonResponse({"wards": []})
    wards = list(
        Ward.objects.filter(province_id=int(province_id)).values("id", "name")
    )
    return JsonResponse({"wards": wards})

