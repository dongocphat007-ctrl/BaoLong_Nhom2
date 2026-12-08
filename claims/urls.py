"""URL patterns for claims app."""

from django.urls import path
from claims import views

app_name = "claims"

urlpatterns = [
    path("", views.overview, name="overview"),
    path("api/xac-thuc/", views.refresh_verification, name="refresh_verification"),
    path(
        "tai-lieu/<slug:slug>/quy-trinh/",
        views.download_guide_pdf,
        {"kind": "process"},
        name="download_process_pdf",
    ),
    path(
        "tai-lieu/<slug:slug>/danh-muc-hsbt/",
        views.download_guide_pdf,
        {"kind": "checklist"},
        name="download_checklist_pdf",
    ),
    path(
        "bieu-mau/<int:pk>/tai-ve/",
        views.download_form_file,
        name="download_form",
    ),
    path("<slug:slug>/", views.guide_detail, name="guide_detail"),
]
