"""Views for insurance product categories, disclosures, and detail pages."""

from django.shortcuts import get_object_or_404, redirect, render
from core.i18n import get_lang, pick
from core.validators import paginate_queryset
from products.models import Product, ProductCategory, ProductDisclosure


def personal_list(request):
    """List personal insurance products."""
    items = Product.objects.filter(
        is_active=True, category__group_type="ca-nhan"
    ).select_related("category")
    return render(
        request,
        "products/personal_list.html",
        {"products": items, "page_title": pick(get_lang(request), "Sản phẩm cá nhân", "Personal Products")},
    )


def enterprise_list(request):
    """List corporate product categories."""
    categories = ProductCategory.objects.filter(group_type="doanh-nghiep").prefetch_related(
        "products"
    )
    return render(
        request,
        "products/enterprise_list.html",
        {"categories": categories, "page_title": pick(get_lang(request), "Sản phẩm doanh nghiệp", "Corporate Products")},
    )


def enterprise_category(request, category_slug):
    """List products within a specific corporate insurance group."""
    category = get_object_or_404(
        ProductCategory, slug=category_slug, group_type="doanh-nghiep"
    )
    items = category.products.filter(is_active=True)
    return render(
        request,
        "products/enterprise_category.html",
        {"category": category, "products": items},
    )


def online_list(request):
    """Display approved online insurance channels and products."""
    disclosures = ProductDisclosure.objects.filter(disclosure_type="online")
    return render(
        request,
        "products/disclosure_list.html",
        {
            "page_title": pick(get_lang(request), "Sản phẩm trên môi trường mạng", "Online Products & Digital Channels"),
            "page_obj": paginate_queryset(request, disclosures, per_page=6),
        },
    )


def disclosure_list(request):
    """Paginated list of new product disclosures."""
    disclosures = ProductDisclosure.objects.filter(disclosure_type="new-product")
    return render(
        request,
        "products/disclosure_list.html",
        {
            "page_title": pick(get_lang(request), "Công bố sản phẩm mới", "New Product Disclosures"),
            "page_obj": paginate_queryset(request, disclosures, per_page=6),
        },
    )


def product_detail(request, slug):
    """Show product detail page with benefit tabs, PDF links, and FAQ accordions."""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    if product.is_online_bta:
        return redirect("orders:register")
    related = (
        Product.objects.filter(category=product.category, is_active=True)
        .exclude(pk=product.pk)[:4]
    )
    return render(
        request,
        "products/product_detail.html",
        {
            "product": product,
            "benefit_tabs": product.benefit_tabs.all(),
            "faqs": product.faqs.all(),
            "related_products": related,
        },
    )

