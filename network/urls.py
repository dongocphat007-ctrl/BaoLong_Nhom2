"""URL patterns for network app."""

from django.urls import path
from network import views

app_name = "network"

urlpatterns = [
    path("", views.network_list, name="list"),
    path("api/wards/", views.wards_api, name="wards_api"),
]

