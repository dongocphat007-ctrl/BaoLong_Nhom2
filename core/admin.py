"""Admin registrations for core app."""

from django.contrib import admin
from core.models import Award, BannerSlide, QuickLink, SiteSetting


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ("company_name", "hotline", "email")


@admin.register(BannerSlide)
class BannerSlideAdmin(admin.ModelAdmin):
    list_display = ("title", "gradient_theme", "order", "is_active")
    list_editable = ("order", "is_active")
    search_fields = ("title", "subtitle")


@admin.register(Award)
class AwardAdmin(admin.ModelAdmin):
    list_display = ("year", "title", "issuer", "order")
    list_filter = ("year",)
    search_fields = ("title", "issuer")


@admin.register(QuickLink)
class QuickLinkAdmin(admin.ModelAdmin):
    list_display = ("title", "button_label", "target_url", "order")
    list_editable = ("order",)

