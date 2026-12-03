"""URL patterns for products app."""

from django.urls import path
from products import views

app_name = "products"

urlpatterns = [
    path("ca-nhan/", views.personal_list, name="personal_list"),
    path("doanh-nghiep/", views.enterprise_list, name="enterprise_list"),
    path(
        "doanh-nghiep/<slug:category_slug>/",
        views.enterprise_category,
        name="enterprise_category",
    ),
    path("moi-truong-mang/", views.online_list, name="online_list"),
    path("cong-bo-moi/", views.disclosure_list, name="disclosure_list"),
    path("<slug:slug>/", views.product_detail, name="detail"),
]

