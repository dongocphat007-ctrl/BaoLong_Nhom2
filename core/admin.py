"""Admin registrations for core app with seasonal theme orchestration."""

from django.contrib import admin, messages
from django.shortcuts import get_object_or_404, redirect
from django.templatetags.static import static
from django.urls import path, reverse
from django.utils.html import format_html
from django.views.decorators.http import require_POST

from core.models import Award, BannerSlide, QuickLink, SeasonalTheme, SiteSetting
from core.theme import resolve_active_theme, resolve_season_artwork


@admin.register(SeasonalTheme)
class SeasonalThemeAdmin(admin.ModelAdmin):
    list_display = (
        "artwork_thumb",
        "name",
        "live_status",
        "season_type",
        "schedule_display",
        "particle_effect",
        "season_mascot",
        "color_swatch",
        "is_active",
        "force_active",
        "row_actions",
    )
    list_display_links = ("artwork_thumb", "name")
    list_editable = ("particle_effect", "season_mascot", "is_active", "force_active")
    list_filter = ("season_type", "particle_effect", "is_active", "force_active")
    search_fields = ("name", "code", "banner_tagline")
    prepopulated_fields = {"code": ("name",)}
    actions = ("activate_forced_theme", "restore_auto_schedule")
    fieldsets = (
        (
            "1. Thông tin chung & Trạng thái điều phối",
            {
                "fields": (
                    ("name", "code"),
                    ("season_type", "priority"),
                    ("is_active", "force_active"),
                )
            },
        ),
        (
            "2. Lịch tự động theo Ngày / Tháng (hỗ trợ vắt qua năm mới)",
            {
                "fields": (
                    ("start_day", "start_month"),
                    ("end_day", "end_month"),
                )
            },
        ),
        (
            "3. Bảng màu Luxury BCTN 2025 & Gradient",
            {
                "fields": (
                    ("primary_color", "secondary_color"),
                    ("accent_gold_start", "accent_gold_end"),
                    ("surface_tint",),
                    "hero_bg_gradient",
                    ("badge_label", "banner_tagline"),
                )
            },
        ),
        (
            "4. Điều phối Hiệu ứng (Canvas, Preloader, Scroll Reveal, SVG Rings & Trang trí)",
            {
                "fields": (
                    ("particle_effect", "season_mascot"),
                    ("particle_density", "particle_speed"),
                    (
                        "enable_preloader",
                        "enable_scroll_reveal",
                        "enable_constellation_rings",
                        "enable_cursor_glow",
                    ),
                    (
                        "enable_scroll_line_draw",
                        "enable_gold_shimmer",
                        "enable_seasonal_side_decor",
                    ),
                )
            },
        ),
    )

    def get_urls(self):
        custom = [
            path(
                "<int:theme_id>/activate/",
                self.admin_site.admin_view(require_POST(self.activate_single_theme_view)),
                name="core_seasonaltheme_activate",
            ),
            path(
                "restore-auto/",
                self.admin_site.admin_view(require_POST(self.restore_auto_view)),
                name="core_seasonaltheme_restore_auto",
            ),
        ]
        return custom + super().get_urls()

    def changelist_view(self, request, extra_context=None):
        setting = SiteSetting.objects.select_related("manual_theme").first() or SiteSetting()
        live_theme, _ = resolve_active_theme(None, setting)
        self._live_theme_code = getattr(live_theme, "code", "")
        ctx = dict(extra_context or {})
        ctx.update(
            {
                "live_theme": live_theme,
                "live_artwork_url": static(resolve_season_artwork(live_theme)),
                "site_setting_obj": setting,
                "sitesetting_admin_url": reverse("admin:core_sitesetting_changelist"),
                "restore_auto_url": reverse("admin:core_seasonaltheme_restore_auto"),
            }
        )
        return super().changelist_view(request, extra_context=ctx)

    def activate_single_theme_view(self, request, theme_id):
        obj = get_object_or_404(SeasonalTheme, pk=theme_id)
        SeasonalTheme.objects.update(force_active=False)
        obj.is_active = True
        obj.force_active = True
        obj.save()
        setting = SiteSetting.objects.first()
        if setting:
            setting.theme_mode = "auto"
            setting.enable_ambient_effects = True
            setting.save(update_fields=["theme_mode", "enable_ambient_effects"])
        messages.success(
            request,
            f"Đã chuyển toàn website sang giao diện & hiệu ứng: {obj.name}.",
        )
        return redirect("admin:core_seasonaltheme_changelist")

    def restore_auto_view(self, request):
        SeasonalTheme.objects.update(force_active=False)
        setting = SiteSetting.objects.first()
        if setting:
            setting.theme_mode = "auto"
            setting.save(update_fields=["theme_mode"])
        messages.success(
            request,
            "Đã trả về chế độ tự động chuyển mùa theo Lịch Ngày/Tháng hiện tại.",
        )
        return redirect("admin:core_seasonaltheme_changelist")

    @admin.display(description="Tác phẩm 3D")
    def artwork_thumb(self, obj):
        url = static(resolve_season_artwork(obj))
        return format_html(
            '<img src="{}" alt="{}" style="width:40px;height:40px;object-fit:cover;'
            'border-radius:50%;border:2px solid #e0c25c;display:block;">',
            url,
            obj.name,
        )

    @admin.display(description="Trạng thái Web")
    def live_status(self, obj):
        live_code = getattr(self, "_live_theme_code", "")
        if not live_code:
            setting = SiteSetting.objects.select_related("manual_theme").first() or SiteSetting()
            live_theme, _ = resolve_active_theme(None, setting)
            live_code = getattr(live_theme, "code", "")
        if obj.code == live_code:
            return format_html(
                '<span style="background:#dcfce7;color:#166534;border:1px solid #86efac;'
                'padding:3px 9px;border-radius:99px;font-weight:700;font-size:11px;white-space:nowrap;">'
                '● ĐANG PHÁT</span>'
            )
        if not obj.is_active:
            return format_html(
                '<span style="background:#f1f5f9;color:#64748b;padding:3px 9px;border-radius:99px;'
                'font-size:11px;white-space:nowrap;">Đang tắt</span>'
            )
        return format_html(
            '<span style="background:#fef9c3;color:#854d0e;padding:3px 9px;border-radius:99px;'
            'font-size:11px;white-space:nowrap;">Chờ tới lịch</span>'
        )

    @admin.display(description="Lịch chạy")
    def schedule_display(self, obj):
        return obj.schedule_window

    @admin.display(description="Bảng màu")
    def color_swatch(self, obj):
        return format_html(
            '<span style="display:inline-flex;gap:4px;align-items:center;">'
            '<span style="width:16px;height:16px;border-radius:4px;background:{};border:1px solid #cbd5e1;" title="Primary"></span>'
            '<span style="width:16px;height:16px;border-radius:4px;background:{};border:1px solid #cbd5e1;" title="Accent 1"></span>'
            '<span style="width:16px;height:16px;border-radius:4px;background:{};border:1px solid #cbd5e1;" title="Accent 2"></span>'
            "</span>",
            obj.primary_color,
            obj.accent_gold_start,
            obj.accent_gold_end,
        )

    @admin.display(description="Điều phối nhanh")
    def row_actions(self, obj):
        act_url = reverse("admin:core_seasonaltheme_activate", args=[obj.pk])
        edit_url = reverse("admin:core_seasonaltheme_change", args=[obj.pk])
        return format_html(
            '<div style="display:inline-flex;gap:6px;align-items:center;">'
            '<button type="submit" formaction="{}" formmethod="post" formnovalidate '
            'style="background:#0f766e;color:#fff;border:0;padding:4px 10px;border-radius:12px;'
            'cursor:pointer;font-weight:700;font-size:11.5px;white-space:nowrap;">▶ Phát ngay</button>'
            '<a class="button" href="{}" '
            'style="background:#146187;color:#fff;padding:4px 10px;border-radius:12px;font-size:11.5px;white-space:nowrap;">✎ Sửa</a>'
            "</div>",
            act_url,
            edit_url,
        )

    @admin.action(description="Kích hoạt NGAY giao diện đã chọn (ưu tiên hàng đầu)")
    def activate_forced_theme(self, request, queryset):
        selected = queryset.first()
        if not selected:
            return
        SeasonalTheme.objects.update(force_active=False)
        selected.is_active = True
        selected.force_active = True
        selected.save()
        setting = SiteSetting.objects.first()
        if setting:
            setting.theme_mode = "auto"
            setting.enable_ambient_effects = True
            setting.save(update_fields=["theme_mode", "enable_ambient_effects"])
        self.message_user(
            request,
            f"Đã kích hoạt ngay giao diện '{selected.name}' trên toàn website.",
        )

    @admin.action(description="Trả về chế độ TỰ ĐỘNG theo Lịch Mùa (tắt ghi đè)")
    def restore_auto_schedule(self, request, queryset):
        SeasonalTheme.objects.update(force_active=False)
        setting = SiteSetting.objects.first()
        if setting:
            setting.theme_mode = "auto"
            setting.save(update_fields=["theme_mode"])
        self.message_user(
            request,
            "Đã bật lại chế độ tự động chuyển hiệu ứng theo Lịch Mùa hiện tại.",
        )


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = (
        "company_name",
        "active_season_badge",
        "theme_mode",
        "manual_theme",
        "zodiac_year",
        "zodiac_mascot",
        "enable_ambient_effects",
        "enable_zodiac_parade",
        "season_console_link",
    )
    list_editable = (
        "theme_mode",
        "manual_theme",
        "zodiac_mascot",
        "enable_ambient_effects",
        "enable_zodiac_parade",
    )
    fieldsets = (
        (
            "Điều phối Giao diện, Linh vật Năm & Hiệu ứng Theo Mùa",
            {
                "fields": (
                    "theme_mode",
                    "manual_theme",
                    ("zodiac_year", "zodiac_mascot"),
                    ("enable_zodiac_parade", "parade_repeat_seconds"),
                    (
                        "enable_ambient_effects",
                        "enable_seasonal_banner",
                    ),
                )
            },
        ),
        (
            "Thông tin Doanh nghiệp & Liên hệ",
            {
                "fields": (
                    "company_name",
                    "address",
                    ("phone", "hotline", "email"),
                    "license_info",
                    ("facebook_url", "youtube_url"),
                    ("messenger_url", "zalo_oaid"),
                )
            },
        ),
    )

    @admin.display(description="Mùa đang phát")
    def active_season_badge(self, obj):
        live_theme, _ = resolve_active_theme(None, obj)
        thumb = static(resolve_season_artwork(live_theme))
        return format_html(
            '<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;">'
            '<img src="{}" style="width:24px;height:24px;border-radius:50%;object-fit:cover;border:1px solid #e0c25c;">'
            '<strong>{}</strong>'
            "</span>",
            thumb,
            live_theme.name,
        )

    @admin.display(description="Bảng chọn Mùa")
    def season_console_link(self, obj):
        return format_html(
            '<a class="button" href="{}" style="background:#146187;color:#fff;padding:4px 10px;border-radius:12px;white-space:nowrap;">'
            "🎛 Chỉnh &amp; Chuyển Mùa</a>",
            reverse("admin:core_seasonaltheme_changelist"),
        )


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
