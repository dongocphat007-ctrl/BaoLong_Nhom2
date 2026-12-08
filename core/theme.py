"""Seasonal theme resolution helper orchestrated via Django Admin."""

from datetime import date
from types import SimpleNamespace
from django.utils import timezone


DEFAULT_THEME_DATA = {
    "code": "default",
    "name": "BCTN 2025 Luxury (Mặc định)",
    "season_type": "standard",
    "start_month": 1,
    "start_day": 1,
    "end_month": 12,
    "end_day": 31,
    "primary_color": "#146187",
    "secondary_color": "#0968b1",
    "accent_gold_start": "#e0c25c",
    "accent_gold_end": "#a88742",
    "surface_tint": "#f5f7fa",
    "hero_bg_gradient": "linear-gradient(135deg, #ffffff 0%, #f3f7fb 52%, #fbf6e8 100%)",
    "banner_tagline": "Đồng hành — Đồng chia sẻ | Giao diện Chuẩn Báo Long 2025",
    "badge_label": "BẢO LONG • SẮC VÀNG TRI ÂN",
    "particle_effect": "constellation",
    "particle_density": 42,
    "particle_speed": 1.0,
    "enable_preloader": True,
    "enable_scroll_reveal": True,
    "enable_constellation_rings": True,
    "enable_cursor_glow": True,
    "enable_scroll_line_draw": True,
    "enable_gold_shimmer": True,
    "enable_seasonal_side_decor": True,
    "season_mascot": "auto",
}

ZODIAC_CYCLE = [
    ("rat", "Chuột Vàng", "Tý"),
    ("ox", "Trâu Vàng", "Sửu"),
    ("tiger", "Hổ Vàng", "Dần"),
    ("cat", "Mèo Vàng", "Mão"),
    ("dragon", "Rồng Vàng", "Thìn"),
    ("snake", "Rắn Vàng", "Tỵ"),
    ("horse", "Ngựa Vàng", "Ngọ"),
    ("goat", "Dê Vàng", "Mùi"),
    ("monkey", "Khỉ Vàng", "Thân"),
    ("rooster", "Gà Trống Vàng", "Dậu"),
    ("dog", "Chó Vàng", "Tuất"),
    ("pig", "Heo Vàng", "Hợi"),
]

SEASON_MASCOT_MAP = {
    "winter": ("santa", "Ông Già Noel & Tuần Lộc"),
    "spring": ("lion_dance", "Múa Lân Chúc Tết"),
    "summer": ("summer_balloon", "Khinh Khí Cầu Mùa Hè"),
    "autumn": ("lantern_carp", "Đèn Lồng & Cá Chép Trung Thu"),
    "standard": ("constellation_star", "Tinh Cầu Bảo Long 2025"),
}

SEASON_MASCOT_LABELS = {
    "santa": "Ông Già Noel & Tuần Lộc",
    "lion_dance": "Múa Lân Chúc Tết",
    "summer_balloon": "Khinh Khí Cầu & Hải Âu Mùa Hè",
    "lantern_carp": "Cá Chép Trông Trăng & Đèn Ông Sao",
    "newyear_gala": "Chào Năm Mới • Pháo Hoa Rực Rỡ",
    "constellation_star": "Tinh Cầu Bảo Long 2025",
}


def resolve_season_artwork(theme_obj):
    """Return bespoke 3D sculpture image static path tailored to each SeasonalTheme."""
    code = getattr(theme_obj, "code", "")
    particle = getattr(theme_obj, "particle_effect", "")
    season = getattr(theme_obj, "season_type", "standard")
    if particle == "fireworks" or code == "newyear_fireworks":
        return "img/seasons/newyear.jpg"
    mapping = {
        "winter": "img/seasons/winter.jpg",
        "spring": "img/seasons/spring.jpg",
        "summer": "img/seasons/summer.jpg",
        "autumn": "img/seasons/autumn.jpg",
    }
    return mapping.get(season, "img/seasons/standard.jpg")


def resolve_zodiac_for_year(year):
    """Map Gregorian/Lunar cycle year cleanly to (code, display_name, chi_name). 2026 -> horse."""
    code, name, chi = ZODIAC_CYCLE[(int(year) - 4) % 12]
    return code, f"Linh vật {year} • {name} ({chi})"


def resolve_parade_sequence(request, site_setting, active_theme):
    """Resolve Act 1 (Year Zodiac Mascot) followed by Act 2 (Current Season Character)."""
    if not getattr(site_setting, "enable_ambient_effects", True) or not getattr(
        site_setting, "enable_zodiac_parade", True
    ):
        return {
            "enabled": False,
            "act1_code": "none",
            "act1_label": "",
            "act2_code": "none",
            "act2_label": "",
            "repeat_seconds": 0,
            "zodiac_year": 2026,
        }

    year_val = getattr(site_setting, "zodiac_year", 2026) or timezone.localdate().year
    mascot_choice = getattr(site_setting, "zodiac_mascot", "auto")

    if mascot_choice == "none":
        act1_code, act1_label = "none", ""
    elif mascot_choice == "auto":
        act1_code, act1_label = resolve_zodiac_for_year(year_val)
    else:
        matched = next((item for item in ZODIAC_CYCLE if item[0] == mascot_choice), None)
        if matched:
            act1_code, act1_label = matched[0], f"Linh vật {year_val} • {matched[1]} ({matched[2]})"
        else:
            act1_code, act1_label = resolve_zodiac_for_year(year_val)

    season_mascot_cfg = getattr(active_theme, "season_mascot", "auto")
    season_type = getattr(active_theme, "season_type", "standard")
    particle_effect = getattr(active_theme, "particle_effect", "")
    theme_code = getattr(active_theme, "code", "")
    if season_mascot_cfg == "none":
        act2_code, act2_label = "none", ""
    elif season_mascot_cfg == "auto":
        if particle_effect == "fireworks" or theme_code == "newyear_fireworks":
            act2_code, act2_label = ("newyear_gala", SEASON_MASCOT_LABELS["newyear_gala"])
        else:
            act2_code, act2_label = SEASON_MASCOT_MAP.get(
                season_type, ("constellation_star", SEASON_MASCOT_LABELS["constellation_star"])
            )
    else:
        act2_code = season_mascot_cfg
        act2_label = SEASON_MASCOT_LABELS.get(season_mascot_cfg, active_theme.name)

    return {
        "enabled": act1_code != "none" or act2_code != "none",
        "act1_code": act1_code,
        "act1_label": act1_label,
        "act2_code": act2_code,
        "act2_label": act2_label,
        "repeat_seconds": int(getattr(site_setting, "parade_repeat_seconds", 0) or 0),
        "zodiac_year": year_val,
    }


def matches_season_date(theme, target_date=None):
    """Return True if target_date falls within theme's inclusive MM/DD schedule (supports year-wrap)."""
    if target_date is None:
        target_date = timezone.localdate()
    elif not isinstance(target_date, date):
        target_date = timezone.localdate()

    start_md = (theme.start_month, theme.start_day)
    end_md = (theme.end_month, theme.end_day)
    curr_md = (target_date.month, target_date.day)

    if start_md <= end_md:
        return start_md <= curr_md <= end_md
    # Year-wrapping season (e.g., Winter Nov 16 -> Jan 14)
    return curr_md >= start_md or curr_md <= end_md


def resolve_active_theme(request, site_setting, today=None):
    """Resolve active SeasonalTheme according to preview query, SiteSetting mode, force_active, and date schedule."""
    from core.models import SeasonalTheme

    active_qs = SeasonalTheme.objects.filter(is_active=True).order_by("priority", "id")

    # Never allow frontend URL/session overrides; themes are strictly controlled by Django Admin
    if request and hasattr(request, "session"):
        request.session.pop("preview_theme_code", None)

    mode = getattr(site_setting, "theme_mode", "auto")

    # 2. Manual lock from Django Admin SiteSetting
    if mode == "manual" and getattr(site_setting, "manual_theme_id", None):
        manual_obj = site_setting.manual_theme
        if manual_obj:
            return manual_obj, False

    # 3. Auto seasonal mode (force_active override first, then date schedule, then standard default)
    if mode == "auto":
        forced = active_qs.filter(force_active=True).first()
        if forced:
            return forced, False

        target_date = today or timezone.localdate()
        # Check non-standard seasonal themes first so specific seasons beat full-year fallback
        seasonal_candidates = active_qs.exclude(season_type="standard")
        for candidate in seasonal_candidates:
            if matches_season_date(candidate, target_date):
                return candidate, False

    # 4. Standard BCTN 2025 fallback
    default_db = (
        SeasonalTheme.objects.filter(code="default", is_active=True).first()
        or SeasonalTheme.objects.filter(season_type="standard", is_active=True).first()
    )
    if default_db:
        return default_db, False

    return SimpleNamespace(**DEFAULT_THEME_DATA), False
