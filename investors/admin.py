"""Admin configuration for investors app."""

from django.contrib import admin
from investors.models import InvestorDocument


@admin.register(InvestorDocument)
class InvestorDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "year", "published_date")
    list_filter = ("category", "year")
    search_fields = ("title", "summary")

