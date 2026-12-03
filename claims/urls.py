"""URL patterns for claims app."""

from django.urls import path
from claims import views

app_name = "claims"

urlpatterns = [
    path("", views.overview, name="overview"),
    path("<slug:slug>/", views.guide_detail, name="guide_detail"),
]

