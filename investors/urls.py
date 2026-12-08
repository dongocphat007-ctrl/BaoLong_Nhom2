"""URL patterns for investors app."""

from django.urls import path
from investors import views

app_name = "investors"

urlpatterns = [
    path("", views.investor_list, name="list"),
    path("api/filter/", views.investor_filter_api, name="filter_api"),
    path("tai-lieu/<int:pk>/pdf/", views.investor_pdf, name="download_pdf"),
]

