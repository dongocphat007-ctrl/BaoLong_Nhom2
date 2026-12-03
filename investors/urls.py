"""URL patterns for investors app."""

from django.urls import path
from investors import views

app_name = "investors"

urlpatterns = [
    path("", views.investor_list, name="list"),
]

