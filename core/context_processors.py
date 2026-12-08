"""Global template context processor for navigation, settings, seasonal themes, and language switching."""

from core.i18n import UI_TEXT, get_lang, translate_text
from core.models import SeasonalTheme, SiteSetting
from core.theme import resolve_active_theme, resolve_parade_sequence, resolve_season_artwork


def site_context(request):
    """Inject global settings, i18n navigation labels, and shared menu items."""
    from claims.models import ClaimGuide
    from cms.models import NewsCategory

    lang = get_lang(request)
    site_setting = SiteSetting.objects.select_related("manual_theme").first() or SiteSetting()
    active_theme, is_theme_preview = resolve_active_theme(request, site_setting)
    all_themes = list(SeasonalTheme.objects.filter(is_active=True).order_by("priority", "id"))
    for st in all_themes:
        st.artwork_path = resolve_season_artwork(st)
    effects_enabled = bool(getattr(site_setting, "enable_ambient_effects", True))
    parade_config = resolve_parade_sequence(request, site_setting, active_theme)
    if lang == "en" and parade_config.get("enabled"):
        parade_config["act1_label"] = translate_text(parade_config.get("act1_label", ""), "en")
        parade_config["act2_label"] = translate_text(parade_config.get("act2_label", ""), "en")
    season_artwork_path = resolve_season_artwork(active_theme)

    return {
        "site_setting": site_setting,
        "active_theme": active_theme,
        "season_artwork_path": season_artwork_path,
        "is_theme_preview": is_theme_preview,
        "seasonal_themes": all_themes,
        "effects_enabled": effects_enabled,
        "parade_config": parade_config,
        "current_lang": lang,
        "t": UI_TEXT[lang],
        "nav_claim_guides": ClaimGuide.objects.all()[:5],
        "nav_news_categories": NewsCategory.objects.all()[:4],
    }

