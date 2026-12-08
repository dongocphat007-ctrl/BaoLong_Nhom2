"""Views for About Us, Policies, News & Events, and Contact."""

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from cms.forms import ContactForm
from core.i18n import get_lang, localize_form, pick
from cms.models import (
    Article,
    CompanyMilestone,
    ContactDocument,
    LeadershipMember,
    NewsCategory,
    PolicyDocument,
)
from core.models import Award
from core.validators import paginate_queryset


def about_page(request):
    """Render About Us page with timeline, 3 leadership tabs, and achievements."""
    milestones = CompanyMilestone.objects.all()
    hdqt = LeadershipMember.objects.filter(group="hdqt")
    bks = LeadershipMember.objects.filter(group="bks")
    btgd = LeadershipMember.objects.filter(group="btgd")
    awards = Award.objects.all()[:6]
    return render(
        request,
        "cms/about.html",
        {
            "milestones": milestones,
            "hdqt": hdqt,
            "bks": bks,
            "btgd": btgd,
            "awards": awards,
        },
    )


def policy_page(request):
    """Render Policy documents (including Personal Data Protection Policy)."""
    policies = PolicyDocument.objects.all()
    return render(request, "cms/policy.html", {"policies": policies})


def news_list(request, category_slug=None):
    """Render paginated News & Events list, optionally filtered by category."""
    categories = NewsCategory.objects.all()
    active_category = None
    articles = Article.objects.filter(is_published=True).select_related("category")
    if category_slug:
        active_category = get_object_or_404(NewsCategory, slug=category_slug)
        articles = articles.filter(category=active_category)

    return render(
        request,
        "cms/news_list.html",
        {
            "categories": categories,
            "active_category": active_category,
            "page_obj": paginate_queryset(request, articles, per_page=6),
        },
    )


def news_detail(request, slug):
    """Render article detail with up to 5 related articles."""
    article = get_object_or_404(Article, slug=slug, is_published=True)
    related = (
        Article.objects.filter(is_published=True)
        .exclude(pk=article.pk)
        .order_by("-published_at")[:5]
    )
    return render(
        request,
        "cms/news_detail.html",
        {"article": article, "related_articles": related},
    )


def contact_page(request):
    """Render Contact info, workflow documents, and ContactForm."""
    lang = get_lang(request)
    documents = ContactDocument.objects.all()
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                pick(
                    lang,
                    "Cảm ơn bạn đã liên hệ! Bảo Long đã tiếp nhận thông tin của bạn.",
                    "Thank you for reaching out! Bao Long has received your inquiry.",
                ),
            )
            return redirect("cms:contact")
        localize_form(form, lang)
    else:
        form = localize_form(ContactForm(), lang)

    return render(
        request,
        "cms/contact.html",
        {"documents": documents, "form": form},
    )

