"""Admin registrations for cms app."""

from django.contrib import admin
from cms.models import (
    Article,
    CompanyMilestone,
    ContactDocument,
    ContactMessage,
    LeadershipMember,
    NewsCategory,
    PolicyDocument,
)


@admin.register(CompanyMilestone)
class CompanyMilestoneAdmin(admin.ModelAdmin):
    list_display = ("year", "title", "order")
    list_editable = ("order",)


@admin.register(LeadershipMember)
class LeadershipMemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "group", "position", "order")
    list_filter = ("group",)
    search_fields = ("full_name", "position")


@admin.register(PolicyDocument)
class PolicyDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "order")


@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "order")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "published_at", "is_featured", "is_published")
    list_filter = ("category", "is_featured", "is_published", "published_at")
    search_fields = ("title", "summary")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(ContactDocument)
class ContactDocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "order")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "email", "created_at")
    search_fields = ("full_name", "email", "phone", "content")
    readonly_fields = ("created_at",)

