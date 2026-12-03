"""Admin registrations for claims app."""

from django.contrib import admin
from claims.models import ClaimFormFile, ClaimGuide, ClaimRequest


class ClaimFormFileInline(admin.TabularInline):
    model = ClaimFormFile
    extra = 1


@admin.register(ClaimGuide)
class ClaimGuideAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "order")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ClaimFormFileInline]


@admin.register(ClaimRequest)
class ClaimRequestAdmin(admin.ModelAdmin):
    list_display = (
        "claim_code",
        "full_name",
        "phone",
        "policy_number",
        "status",
        "created_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("claim_code", "full_name", "phone", "policy_number", "title")
    readonly_fields = ("claim_code", "created_at")

