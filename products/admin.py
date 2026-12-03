"""Admin configuration for products app."""

from django.contrib import admin
from products.models import (
    Product,
    ProductBenefitTab,
    ProductCategory,
    ProductDisclosure,
    ProductFAQ,
)


class ProductBenefitTabInline(admin.TabularInline):
    model = ProductBenefitTab
    extra = 1


class ProductFAQInline(admin.TabularInline):
    model = ProductFAQ
    extra = 1


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "group_type", "slug", "order")
    list_filter = ("group_type",)
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_featured", "is_online_bta", "is_active", "order")
    list_filter = ("category__group_type", "category", "is_featured", "is_active")
    search_fields = ("name", "summary")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProductBenefitTabInline, ProductFAQInline]


@admin.register(ProductDisclosure)
class ProductDisclosureAdmin(admin.ModelAdmin):
    list_display = ("title", "disclosure_type", "published_date")
    list_filter = ("disclosure_type", "published_date")
    search_fields = ("title", "summary")

