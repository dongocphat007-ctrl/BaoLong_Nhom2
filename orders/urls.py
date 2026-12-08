"""URL patterns for orders (Bao Tam An portal)."""

from django.urls import path
from orders import views

app_name = "orders"

urlpatterns = [
    path("", views.portal_home, name="portal_home"),
    path("dang-ky/", views.register_order, name="register"),
    path("don-hang/<str:order_code>/", views.order_detail, name="order_detail"),
    path(
        "don-hang/<str:order_code>/thanh-toan/",
        views.confirm_payment,
        name="confirm_payment",
    ),
    path("dang-nhap/", views.customer_login, name="login"),
    path("dang-xuat/", views.customer_logout, name="logout"),
]

