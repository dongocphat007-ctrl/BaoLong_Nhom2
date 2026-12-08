"""Admin registrations for lookup app."""

from django.contrib import admin
from lookup.models import PaymentRecord, PolicyCertificate


@admin.register(PolicyCertificate)
class PolicyCertificateAdmin(admin.ModelAdmin):
    list_display = (
        "cert_number",
        "cert_type",
        "holder_name",
        "license_plate",
        "id_number",
        "valid_from",
        "valid_to",
        "status",
    )
    list_filter = ("cert_type", "status")
    search_fields = ("cert_number", "holder_name", "license_plate", "id_number")


@admin.register(PaymentRecord)
class PaymentRecordAdmin(admin.ModelAdmin):
    list_display = (
        "contract_number",
        "lookup_code",
        "holder_name",
        "amount",
        "paid_at",
        "status",
    )
    list_filter = ("status",)
    search_fields = ("contract_number", "lookup_code", "holder_name")

