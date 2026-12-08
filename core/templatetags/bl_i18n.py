"""Built-in template filters for instant Vietnamese <-> English switching."""

from django import template
from core.i18n import translate_text

register = template.Library()


@register.filter(name="tr")
def tr_filter(value, lang="vi"):
    """Translate text/value cleanly when lang == 'en'."""
    return translate_text(value, lang)
