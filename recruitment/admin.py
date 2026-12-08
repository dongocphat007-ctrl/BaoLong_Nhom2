"""Admin registrations for recruitment app."""

from django.contrib import admin
from recruitment.models import AgentRegistration, JobApplication, JobPosting


@admin.register(JobPosting)
class JobPostingAdmin(admin.ModelAdmin):
    list_display = ("title", "location", "year", "deadline", "is_active")
    list_filter = ("year", "location", "is_active")
    search_fields = ("title", "location")


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "email", "job", "agreed_privacy", "created_at")
    list_filter = ("job", "agreed_privacy")
    search_fields = ("full_name", "email", "phone")
    readonly_fields = ("created_at",)


@admin.register(AgentRegistration)
class AgentRegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "province", "ward", "id_number", "created_at")
    list_filter = ("province", "gender")
    search_fields = ("full_name", "phone", "id_number")
    readonly_fields = ("created_at",)

