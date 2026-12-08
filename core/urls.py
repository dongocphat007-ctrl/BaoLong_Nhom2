"""URL patterns for core app."""

from django.urls import path
from core import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("tim-kiem/", views.global_search, name="search"),
    path("ngon-ngu/", views.set_language, name="set_language"),
    path("sitemap/", views.sitemap_view, name="sitemap"),
    path("favicon.ico", views.favicon_view, name="favicon"),
]

