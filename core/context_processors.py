"""Global template context processor for navigation, settings, and language switching."""

from core.models import SiteSetting


NAV_TRANSLATIONS = {
    "vi": {
        "home": "Trang chủ",
        "about": "Giới thiệu",
        "products": "Sản phẩm",
        "products_corp": "Sản phẩm doanh nghiệp",
        "products_pers": "Sản phẩm cá nhân",
        "products_online": "Sản phẩm trên môi trường mạng",
        "products_new": "Công bố sản phẩm mới",
        "investors": "Nhà đầu tư",
        "claims": "Bồi thường",
        "recruitment_agent": "Tuyển dụng - Đại lý",
        "recruitment": "Tuyển dụng",
        "agent": "Đại lý",
        "network": "Mạng lưới",
        "news": "Tin tức - Sự kiện",
        "contact": "Liên hệ",
        "lookup": "Cổng tra cứu",
        "lookup_info": "Tra cứu thông tin (GCNBH)",
        "lookup_payment": "Tra cứu thanh toán",
        "lookup_claim": "Tra cứu tiến độ bồi thường",
        "bta_portal": "Mua bảo hiểm Bảo Tâm An",
        "policy": "Chính sách",
        "policy_privacy": "Bảo vệ và xử lý dữ liệu cá nhân",
        "search_placeholder": "Tìm kiếm...",
        "featured_products": "SẢN PHẨM NỔI BẬT",
        "insurance_by_need": "BẢO HIỂM THEO NHU CẦU",
        "awards": "CHỨNG NHẬN - GIẢI THƯỞNG",
        "news_events": "TIN TỨC - SỰ KIỆN",
        "view_more": "Xem thêm",
        "sitemap": "Sơ đồ trang",
    },
    "en": {
        "home": "Home",
        "about": "About Us",
        "products": "Product",
        "products_corp": "Corporate Products",
        "products_pers": "Personal Products",
        "products_online": "Online Products",
        "products_new": "New Product Disclosure",
        "investors": "Investor",
        "claims": "Claim",
        "recruitment_agent": "Recruitment - Agent",
        "recruitment": "Recruitment",
        "agent": "Agent",
        "network": "Network",
        "news": "News - Events",
        "contact": "Contact",
        "lookup": "Lookup Portal",
        "lookup_info": "Certificate Lookup",
        "lookup_payment": "Payment Lookup",
        "lookup_claim": "Claim Status Lookup",
        "bta_portal": "Bao Tam An Online",
        "policy": "Policy",
        "policy_privacy": "Personal Data Protection Policy",
        "search_placeholder": "Search...",
        "featured_products": "FEATURED PRODUCTS",
        "insurance_by_need": "INSURANCE BY NEED",
        "awards": "CERTIFICATES & AWARDS",
        "news_events": "NEWS & EVENTS",
        "view_more": "Read more",
        "sitemap": "Sitemap",
    },
}


def site_context(request):
    """Inject global settings, i18n navigation labels, and shared menu items."""
    from claims.models import ClaimGuide
    from cms.models import NewsCategory

    lang = request.session.get("site_lang", "vi")
    if lang not in NAV_TRANSLATIONS:
        lang = "vi"

    site_setting = SiteSetting.objects.first() or SiteSetting()
    return {
        "site_setting": site_setting,
        "current_lang": lang,
        "t": NAV_TRANSLATIONS[lang],
        "nav_claim_guides": ClaimGuide.objects.all()[:5],
        "nav_news_categories": NewsCategory.objects.all()[:4],
    }

