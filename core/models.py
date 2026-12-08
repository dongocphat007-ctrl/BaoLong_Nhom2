"""Core models for homepage and global site configuration (TV1 - Đỗ Ngọc Phát)."""

from django.db import models


class SeasonalTheme(models.Model):
    """Django Admin-orchestrated visual & seasonal particle effects configuration."""

    SEASON_CHOICES = [
        ("standard", "Chuẩn BCTN 2025 (Cả năm)"),
        ("spring", "Mùa Xuân / Tết Nguyên Đán"),
        ("summer", "Mùa Hè Rực Rỡ"),
        ("autumn", "Mùa Thu / Trung Thu"),
        ("winter", "Mùa Đông / Lễ Hội Cuối Năm"),
    ]

    EFFECT_CHOICES = [
        ("constellation", "Lưới tinh cầu BCTN 2025 (Constellation)"),
        ("petals", "Hoa mai vàng & Hoa đào rơi (Mùa Xuân)"),
        ("fireworks", "Pháo hoa ánh kim (Lễ / Giao thừa)"),
        ("sunbeams", "Hạt nắng & Bọt biển (Mùa Hè)"),
        ("leaves", "Lá thu vàng rơi & Đèn lồng (Mùa Thu)"),
        ("snowflakes", "Bông tuyết & Sao vàng (Mùa Đông)"),
        ("none", "Tắt hiệu ứng hạt nền"),
    ]

    SEASON_MASCOT_CHOICES = [
        ("auto", "Tự động theo Mùa (Đông = Ông già Noel)"),
        ("santa", "Ông Già Noel & Xe Tuần Lộc (Mùa Đông / Giáng Sinh)"),
        ("lion_dance", "Múa Lân & Bao Lì Xì (Mùa Xuân / Tết)"),
        ("summer_balloon", "Khinh Khí Cầu & Hải Âu (Mùa Hè)"),
        ("lantern_carp", "Cá Chép Trông Trăng & Đèn Ông Sao (Mùa Thu)"),
        ("newyear_gala", "Pháo Hoa & Tinh Cầu Giao Thừa (Năm mới)"),
        ("constellation_star", "Tinh Cầu BCTN & Lục Giác (Chuẩn 2025)"),
        ("none", "Không chạy nhân vật mùa"),
    ]

    code = models.SlugField(max_length=50, unique=True)
    name = models.CharField(max_length=120, verbose_name="Tên giao diện mùa")
    season_type = models.CharField(
        max_length=20, choices=SEASON_CHOICES, default="standard", verbose_name="Loại mùa"
    )
    is_active = models.BooleanField(default=True, verbose_name="Đang bật trong lịch")
    force_active = models.BooleanField(
        default=False,
        verbose_name="Kích hoạt ngay (Ghi đè ngày)",
        help_text="Bật tùy chọn này để ép dùng ngay theme này bất kể ngày hiện tại.",
    )
    priority = models.PositiveIntegerField(default=10, verbose_name="Độ ưu tiên")

    # Calendar schedule (month/day pairs supporting wrap-around like 16/11 -> 14/01)
    start_month = models.PositiveSmallIntegerField(default=1, verbose_name="Tháng bắt đầu (1-12)")
    start_day = models.PositiveSmallIntegerField(default=1, verbose_name="Ngày bắt đầu (1-31)")
    end_month = models.PositiveSmallIntegerField(default=12, verbose_name="Tháng kết thúc (1-12)")
    end_day = models.PositiveSmallIntegerField(default=31, verbose_name="Ngày kết thúc (1-31)")

    # Palette & BCTN 2025 gradients
    primary_color = models.CharField(max_length=20, default="#146187", verbose_name="Màu chính (Primary)")
    secondary_color = models.CharField(max_length=20, default="#0968b1", verbose_name="Màu phụ (Secondary)")
    accent_gold_start = models.CharField(max_length=20, default="#e0c25c", verbose_name="Màu nhấn 1 (Gold/Accent)")
    accent_gold_end = models.CharField(max_length=20, default="#a88742", verbose_name="Màu nhấn 2 (Bronze/Accent)")
    surface_tint = models.CharField(max_length=20, default="#f5f7fa", verbose_name="Màu nền phụ")
    hero_bg_gradient = models.CharField(
        max_length=255,
        default="linear-gradient(135deg, #ffffff 0%, #f3f7fb 52%, #fbf6e8 100%)",
        verbose_name="Gradient nền Hero",
    )

    # Seasonal messaging & badges
    badge_label = models.CharField(
        max_length=80, default="BẢO LONG • SẮC VÀNG TRI ÂN", verbose_name="Nhãn huy hiệu Hero"
    )
    banner_tagline = models.CharField(
        max_length=200,
        blank=True,
        default="Đồng hành — Đồng chia sẻ | Giao diện Chuẩn Bảo Long 2025",
        verbose_name="Dòng chào theo mùa trên Header",
    )

    # Effects orchestration
    particle_effect = models.CharField(
        max_length=30, choices=EFFECT_CHOICES, default="constellation", verbose_name="Hiệu ứng hạt mùa"
    )
    particle_density = models.PositiveIntegerField(
        default=42, verbose_name="Mật độ hạt (10-120)"
    )
    particle_speed = models.FloatField(default=1.0, verbose_name="Tốc độ chuyển động (0.3-2.5)")
    enable_preloader = models.BooleanField(default=True, verbose_name="Bật màn chào vẽ SVG (Preloader)")
    enable_scroll_reveal = models.BooleanField(default=True, verbose_name="Bật hiệu ứng hiện dần khi cuộn")
    enable_constellation_rings = models.BooleanField(
        default=True, verbose_name="Bật vòng xoay đa giác (Kiểu BCTN 2025)"
    )
    enable_cursor_glow = models.BooleanField(
        default=True, verbose_name="Bật tương tác ánh sáng theo chuột"
    )
    enable_scroll_line_draw = models.BooleanField(
        default=True, verbose_name="Bật vẽ nét đa giác & Parallax khi cuộn"
    )
    enable_gold_shimmer = models.BooleanField(
        default=True, verbose_name="Bật vệt ánh kim lướt nút & thẻ (Gold Shimmer)"
    )
    enable_seasonal_side_decor = models.BooleanField(
        default=True, verbose_name="Bật trang trí lề nhẹ theo Mùa (Đèn lồng / Cành mai / Tuyết)"
    )
    season_mascot = models.CharField(
        max_length=30,
        choices=SEASON_MASCOT_CHOICES,
        default="auto",
        verbose_name="Hiệu ứng nhân vật Mùa chạy nối tiếp",
    )

    class Meta:
        ordering = ["priority", "id"]
        verbose_name = "Giao diện & Hiệu ứng theo Mùa"
        verbose_name_plural = "Giao diện & Hiệu ứng theo Mùa"

    def __str__(self):
        return f"{self.name} ({self.get_particle_effect_display()})"

    @property
    def schedule_window(self):
        return f"{self.start_day:02d}/{self.start_month:02d} → {self.end_day:02d}/{self.end_month:02d}"


class SiteSetting(models.Model):
    """Singleton-style corporate contact, legal metadata, and theme orchestration settings."""

    THEME_MODE_CHOICES = [
        ("auto", "Tự động chuyển hiệu ứng theo Lịch Mùa (Django Admin)"),
        ("manual", "Cố định 1 Giao diện Mùa được chọn bên dưới"),
        ("standard", "Chỉ dùng giao diện chuẩn BCTN 2025 (tắt biến thể mùa)"),
    ]

    ZODIAC_MASCOT_CHOICES = [
        ("auto", "Tự động theo Năm (2026 = Ngựa Bính Ngọ)"),
        ("horse", "Ngựa Vàng Phi Nước Đại (2026 — Ngọ)"),
        ("snake", "Rắn Vàng (2025 — Tỵ)"),
        ("goat", "Dê Vàng (2027 — Mùi)"),
        ("dragon", "Rồng Vàng (Thìn)"),
        ("cat", "Mèo / Thỏ Ngọc (Mão)"),
        ("tiger", "Hổ Vàng (Dần)"),
        ("ox", "Trâu Vàng (Sửu)"),
        ("rat", "Chuột Vàng (Tý)"),
        ("monkey", "Khỉ Vàng (Thân)"),
        ("rooster", "Gà Trống Vàng (Dậu)"),
        ("dog", "Chó Vàng (Tuất)"),
        ("pig", "Heo Vàng (Hợi)"),
        ("none", "Tắt linh vật Năm"),
    ]

    company_name = models.CharField(
        max_length=255, default="Tổng Công ty Cổ phần Bảo hiểm Bảo Long"
    )
    address = models.CharField(
        max_length=255,
        default="185 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh",
    )
    phone = models.CharField(max_length=50, default="+84 28 3823 9219")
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

    # Admin orchestration fields
    theme_mode = models.CharField(
        max_length=20,
        choices=THEME_MODE_CHOICES,
        default="auto",
        verbose_name="Chế độ điều phối giao diện",
    )
    manual_theme = models.ForeignKey(
        SeasonalTheme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="selected_by_settings",
        verbose_name="Giao diện chọn cố định",
    )
    enable_ambient_effects = models.BooleanField(
        default=True, verbose_name="Bật toàn bộ hiệu ứng chuyển động"
    )
    enable_seasonal_banner = models.BooleanField(
        default=True, verbose_name="Hiện thanh thông điệp mùa trên Header"
    )
    show_frontend_season_switcher = models.BooleanField(
        default=False, verbose_name="Hiện thanh đổi mùa ngoài web công khai (Mặc định tắt — chỉnh trong Admin)"
    )
    zodiac_year = models.PositiveIntegerField(
        default=2026, verbose_name="Năm linh vật (0 = tự lấy năm hệ thống)"
    )
    zodiac_mascot = models.CharField(
        max_length=20,
        choices=ZODIAC_MASCOT_CHOICES,
        default="auto",
        verbose_name="Linh vật Năm chạy mở màn giữa màn hình",
    )
    enable_zodiac_parade = models.BooleanField(
        default=True,
        verbose_name="Bật diễu hành giữa màn hình (Linh vật Năm -> Nhân vật Mùa)",
    )
    parade_repeat_seconds = models.PositiveIntegerField(
        default=0,
        verbose_name="Chu kỳ lặp lại diễu hành (giây, 0 = chỉ biểu diễn 1 lần mỗi phiên)",
    )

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

