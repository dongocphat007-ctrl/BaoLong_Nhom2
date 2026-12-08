"""URL patterns for cms app."""

from django.urls import path
from cms import views

app_name = "cms"

urlpatterns = [
    path("gioi-thieu/", views.about_page, name="about"),
    path("chinh-sach/", views.policy_page, name="policy"),
    path("tin-tuc/", views.news_list, name="news_list"),
    path("tin-tuc/bai-viet/<slug:slug>/", views.news_detail, name="news_detail"),
    path("tin-tuc/<slug:category_slug>/", views.news_list, name="news_category"),
    path("lien-he/", views.contact_page, name="contact"),
]

