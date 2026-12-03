"""Core models for homepage and global site configuration (TV1 - Đỗ Ngọc Phát)."""

from django.db import models


class SiteSetting(models.Model):
    """Singleton-style corporate contact and legal metadata."""

    company_name = models.CharField(
        max_length=255, default="Tổng Công ty Cổ phần Bảo hiểm Bảo Long"
    )
    address = models.CharField(
        max_length=255,
        default="185 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh",
    )
    phone = models.CharField(max_length=50, default="+84 028 3823 9219")
    hotline = models.CharField(max_length=30, default="1900 545517")
    email = models.EmailField(default="info@baohiembaolong.vn")
    license_info = models.CharField(
        max_length=255,
        default="Giấy phép thành lập và hoạt động: 71GP/KDBH (15/04/2014 - Bộ Tài Chính)",
    )
    facebook_url = models.URLField(
        default="https://vi-vn.facebook.com/tongctcpbaohiembaolong/", blank=True
    )
    youtube_url = models.URLField(
        default="https://www.youtube.com/@BaoHiemBAOLONGChannel", blank=True
    )
    messenger_url = models.URLField(
        default="https://m.me/836525753205526", blank=True
    )
    zalo_oaid = models.CharField(max_length=50, default="3970237356354405183", blank=True)

    class Meta:
        verbose_name = "Cấu hình Website"
        verbose_name_plural = "Cấu hình Website"

    def __str__(self):
        return self.company_name


class BannerSlide(models.Model):
    """Homepage hero banner carousel slide."""

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=255, blank=True)
    badge = models.CharField(max_length=80, blank=True)
    image = models.ImageField(upload_to="banners/", blank=True, null=True)
    gradient_theme = models.CharField(
        max_length=40,
        default="blue",
        choices=[
            ("blue", "Xanh dương Bảo Long"),
            ("navy", "Xanh Navy"),
            ("gold", "Vàng kim"),
            ("teal", "Xanh ngọc"),
        ],
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Banner trang chủ"
        verbose_name_plural = "Banner trang chủ"

    def __str__(self):
        return self.title


class Award(models.Model):
    """Certificates and awards showcased on the homepage."""

    year = models.PositiveIntegerField()
    title = models.CharField(max_length=255)
    issuer = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    detail_url = models.CharField(max_length=255, default="/gioi-thieu/#about-6")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-year", "order", "id"]
        verbose_name = "Chứng nhận - Giải thưởng"
        verbose_name_plural = "Chứng nhận - Giải thưởng"

    def __str__(self):
        return f"{self.year} — {self.title}"


class QuickLink(models.Model):
    """4 quick-action blocks above the footer."""

    title = models.CharField(max_length=150)
    subtitle = models.CharField(max_length=255, blank=True)
    button_label = models.CharField(max_length=100)
    target_url = models.CharField(max_length=255)
    icon_name = models.CharField(max_length=50, default="phone")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Liên kết nhanh"
        verbose_name_plural = "Liên kết nhanh"

    def __str__(self):
        return self.title

