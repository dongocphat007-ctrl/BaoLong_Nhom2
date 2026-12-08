"""Admin registrations for orders app."""

from django.contrib import admin
from orders.models import InsuranceOrder, InsurancePlan


@admin.register(InsurancePlan)
class InsurancePlanAdmin(admin.ModelAdmin):
    list_display = ("name", "code", "coverage_limit", "monthly_fee", "yearly_fee", "order")
    list_editable = ("monthly_fee", "yearly_fee", "order")


@admin.register(InsuranceOrder)
class InsuranceOrderAdmin(admin.ModelAdmin):
    list_display = (
        "order_code",
        "buyer_name",
        "buyer_phone",
        "plan",
        "billing_cycle",
        "calculated_fee",
        "payment_status",
        "created_at",
    )
    list_filter = ("payment_status", "billing_cycle", "plan")
    search_fields = ("order_code", "buyer_name", "buyer_phone", "insured_id_number")
    readonly_fields = ("order_code", "calculated_fee", "created_at")

