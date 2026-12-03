"""Root URL configuration for baolong_project."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Quản trị Bảo hiểm Bảo Long — Nhóm 2"
admin.site.site_title = "BaoLong Admin"
admin.site.index_title = "Bảng điều khiển hệ thống"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("san-pham/", include("products.urls")),
    path("bao-tam-an/", include("orders.urls")),
    path("boi-thuong/", include("claims.urls")),
    path("tra-cuu/", include("lookup.urls")),
    path("mang-luoi/", include("network.urls")),
    path("", include("recruitment.urls")),
    path("nha-dau-tu/", include("investors.urls")),
    path("", include("cms.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

