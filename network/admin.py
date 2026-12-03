"""Admin registrations for network app."""

from django.contrib import admin
from network.models import Branch, Province, Ward


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ("name", "order")
    list_editable = ("order",)


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ("name", "province")
    list_filter = ("province",)
    search_fields = ("name",)


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ("name", "province", "ward", "phone", "is_headquarters")
    list_filter = ("province", "is_headquarters")
    search_fields = ("name", "address", "phone")

