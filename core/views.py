"""Views for homepage, global search, language switching, and sitemap (TV1 - Đỗ Ngọc Phát)."""

import time
from django.db.models import Q
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from cms.models import Article
from core.i18n import get_lang, pick, translate_text
from core.models import Award, BannerSlide, QuickLink
from core.validators import paginate_queryset
from network.models import Branch
from products.models import Product, ProductCategory
from recruitment.models import JobPosting


def home(request):
    """Render homepage mirroring Bao Long Insurance layout."""
    slides = BannerSlide.objects.filter(is_active=True)
    featured_products = Product.objects.filter(is_active=True, is_featured=True)[:9]
    personal_products = Product.objects.filter(
        is_active=True, category__group_type="ca-nhan"
    )[:8]
    enterprise_categories = ProductCategory.objects.filter(group_type="doanh-nghiep")[:6]
    awards = Award.objects.all()
    award_years = sorted({a.year for a in awards}, reverse=True)
    latest_news = list(Article.objects.filter(is_published=True)[:5])
    quick_links = QuickLink.objects.all()[:4]

    return render(
        request,
        "core/home.html",
        {
            "slides": slides,
            "featured_products": featured_products,
            "personal_products": personal_products,
            "enterprise_categories": enterprise_categories,
            "awards": awards,
            "award_years": award_years,
            "lead_news": latest_news[0] if latest_news else None,
            "side_news": latest_news[1:],
            "quick_links": quick_links,
        },
    )


def global_search(request):
    """Search across products, news articles, branches, and job postings."""
    start = time.perf_counter()
    lang = get_lang(request)
    query = request.GET.get("q", "").strip()
    results = []

    if query:
        for product in Product.objects.filter(
            Q(name__icontains=query) | Q(summary__icontains=query),
            is_active=True,
        ):
            results.append(
                {
                    "section": f"{pick(lang, 'Sản phẩm', 'Products')} > {translate_text(product.category.name, lang)}",
                    "title": translate_text(product.name, lang),
                    "snippet": translate_text(product.summary, lang),
                    "url": product.get_absolute_url(),
                }
            )
        for article in Article.objects.filter(
            Q(title__icontains=query) | Q(summary__icontains=query),
            is_published=True,
        ):
            results.append(
                {
                    "section": f"{pick(lang, 'Tin tức', 'News')} > {translate_text(article.category.name, lang)}",
                    "title": translate_text(article.title, lang),
                    "snippet": translate_text(article.summary, lang),
                    "url": article.get_absolute_url(),
                }
            )
        for branch in Branch.objects.filter(
            Q(name__icontains=query) | Q(address__icontains=query)
        ):
            results.append(
                {
                    "section": pick(lang, "Mạng lưới", "Network"),
                    "title": translate_text(branch.name, lang),
                    "snippet": f"{translate_text(branch.address, lang)} — {pick(lang, 'ĐT:', 'Tel:')} {branch.phone}",
                    "url": "/mang-luoi/",
                }
            )
        for job in JobPosting.objects.filter(
            Q(title__icontains=query) | Q(location__icontains=query),
            is_active=True,
        ):
            results.append(
                {
                    "section": pick(lang, "Tuyển dụng", "Careers"),
                    "title": translate_text(job.title, lang),
                    "snippet": f"{pick(lang, 'Khu vực:', 'Location:')} {translate_text(job.location, lang)} — {pick(lang, 'Hạn nộp:', 'Deadline:')} {job.deadline:%d/%m/%Y}",
                    "url": job.get_absolute_url(),
                }
            )

    page_obj = paginate_queryset(request, results, per_page=10)
    elapsed = round(time.perf_counter() - start, 5)
    return render(
        request,
        "core/search_results.html",
        {
            "query": query,
            "page_obj": page_obj,
            "total_count": len(results),
            "elapsed": elapsed,
        },
    )


@require_POST
def set_language(request):
    """Switch active UI language in session safely."""
    lang = request.POST.get("lang", "vi")
    if lang in {"vi", "en"}:
        request.session["site_lang"] = lang
    next_url = request.POST.get("next") or request.META.get("HTTP_REFERER") or "/"
    if not url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
        next_url = "/"
    return redirect(next_url)


def sitemap_view(request):
    """Render structured HTML sitemap of all sections and portals."""
    return render(request, "core/sitemap.html")


def favicon_view(request):
    """Serve clean inline SVG brand icon for /favicon.ico requests."""
    from django.http import HttpResponse

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">'
        '<polygon points="24,2 44,13 44,35 24,46 4,35 4,13" '
        'fill="#146187" stroke="#e0c25c" stroke-width="3"/>'
        '<text x="24" y="29" text-anchor="middle" fill="#fff" '
        'font-size="15" font-weight="800" font-family="Arial">BL</text></svg>'
    )
    return HttpResponse(svg, content_type="image/svg+xml")

