"""URL patterns for lookup app."""

from django.urls import path
from lookup import views

app_name = "lookup"

urlpatterns = [
    path("thong-tin/", views.certificate_lookup, name="certificate"),
    path("thanh-toan/", views.payment_lookup, name="payment"),
    path("boi-thuong/", views.claim_status_lookup, name="claim_status"),
]

