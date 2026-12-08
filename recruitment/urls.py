"""URL patterns for recruitment and agent pages."""

from django.urls import path
from network.views import wards_api
from recruitment import views

app_name = "recruitment"

urlpatterns = [
    path("tuyen-dung/", views.job_list, name="job_list"),
    path("tuyen-dung-dai-ly/tuyen-dung/", views.job_list, name="job_list_alias"),
    path("tuyen-dung/<int:pk>/", views.job_detail, name="job_detail"),
    path("tuyen-dung/api/wards/", wards_api, name="wards_api"),
    path("dai-ly/", views.agent_page, name="agent_page"),
    path("tuyen-dung-dai-ly/dai-ly/", views.agent_page, name="agent_page_alias"),
]

