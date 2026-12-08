"""Seed initial demo data for all 11 modules and 3 portals of BaoLong_Nhom2."""

from datetime import date
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from claims.models import ClaimFormFile, ClaimGuide, ClaimRequest
from cms.models import (
    Article,
    CompanyMilestone,
    ContactDocument,
    LeadershipMember,
    NewsCategory,
    PolicyDocument,
)
from core.models import Award, BannerSlide, QuickLink, SeasonalTheme, SiteSetting
from investors.models import InvestorDocument
from lookup.models import PaymentRecord, PolicyCertificate
from network.models import Branch, Province, Ward
from orders.models import InsurancePlan
from products.models import (
    Product,
    ProductBenefitTab,
    ProductCategory,
    ProductDisclosure,
    ProductFAQ,
)
from recruitment.models import JobPosting


class Command(BaseCommand):
    help = "Populate idempotent sample data across all 9 apps of BaoLong_Nhom2."

    def add_arguments(self, parser):
        parser.add_argument(
            "--skip-users",
            action="store_true",
            help="Skip creating default dev users (useful for fast test setup).",
        )

    def handle(self, *args, **options):
        if not options.get("skip_users"):
            self._seed_users()
        self._seed_core()
        self._seed_products_and_orders()
        self._seed_claims_and_lookup()
        self._seed_network_hr_investors()
        self._seed_cms()
        self.stdout.write(self.style.SUCCESS("Seeded BaoLong_Nhom2 sample data successfully!"))

    def _seed_users(self):
        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser("admin", "admin@baolong-dev.local", "Admin@BaoLong2026")
        if not User.objects.filter(username="khachhang1").exists():
            User.objects.create_user("khachhang1", "khach1@example.com", "BaoLong@2026")

    def _seed_core(self):
        seasonal_themes = [
            {
                "code": "spring_tet",
                "name": "Mùa Xuân / Tết — Hoa Mai & Đào Rơi",
                "season_type": "spring",
                "priority": 1,
                "start_month": 1,
                "start_day": 15,
                "end_month": 2,
                "end_day": 28,
                "primary_color": "#9b1c1c",
                "secondary_color": "#146187",
                "accent_gold_start": "#f3d26b",
                "accent_gold_end": "#b45309",
                "surface_tint": "#fffbeb",
                "hero_bg_gradient": "linear-gradient(135deg, #fffdf7 0%, #fef2f2 48%, #fef3c7 100%)",
                "badge_label": "XUÂN AN KHANG • ĐÓN LỘC BẢO LONG",
                "banner_tagline": "Chúc Mừng Năm Mới — Vững Tin Bảo Long Đồng Hành Trên Mọi Hành Trình",
                "particle_effect": "petals",
                "particle_density": 46,
                "particle_speed": 1.0,
            },
            {
                "code": "summer_sun",
                "name": "Mùa Hè Rực Rỡ — Ánh Nắng & Đại Dương",
                "season_type": "summer",
                "priority": 2,
                "start_month": 5,
                "start_day": 1,
                "end_month": 8,
                "end_day": 31,
                "primary_color": "#0284c7",
                "secondary_color": "#0f766e",
                "accent_gold_start": "#fbbf24",
                "accent_gold_end": "#d97706",
                "surface_tint": "#f0f9ff",
                "hero_bg_gradient": "linear-gradient(135deg, #ffffff 0%, #ecfeff 52%, #fef9c3 100%)",
                "badge_label": "HÈ NĂNG ĐỘNG • DU LỊCH AN TÂM",
                "banner_tagline": "Mùa Hè Tươi Sáng — Bảo vệ trọn vẹn mọi chuyến đi cùng Bảo Long",
                "particle_effect": "sunbeams",
                "particle_density": 40,
                "particle_speed": 0.9,
            },
            {
                "code": "autumn_mid",
                "name": "Mùa Thu / Trung Thu — Lá Vàng Rơi",
                "season_type": "autumn",
                "priority": 3,
                "start_month": 9,
                "start_day": 1,
                "end_month": 11,
                "end_day": 15,
                "primary_color": "#146187",
                "secondary_color": "#b45309",
                "accent_gold_start": "#f59e0b",
                "accent_gold_end": "#92400e",
                "surface_tint": "#fffbeb",
                "hero_bg_gradient": "linear-gradient(135deg, #fffefb 0%, #fef3c7 52%, #f5f7fa 100%)",
                "badge_label": "THU ĐOÀN VIÊN • AN YÊN BỀN VỮNG",
                "banner_tagline": "Mùa Thu Vàng & Tết Trung Thu Sum Vầy cùng Gia đình Bảo Long",
                "particle_effect": "leaves",
                "particle_density": 38,
                "particle_speed": 0.95,
            },
            {
                "code": "newyear_fireworks",
                "name": "Lễ Hội / Giao Thừa — Pháo Hoa Ánh Kim",
                "season_type": "winter",
                "priority": 0,
                "start_month": 12,
                "start_day": 30,
                "end_month": 1,
                "end_day": 3,
                "primary_color": "#0f4c75",
                "secondary_color": "#146187",
                "accent_gold_start": "#fde047",
                "accent_gold_end": "#b45309",
                "surface_tint": "#f8fafc",
                "hero_bg_gradient": "linear-gradient(135deg, #ffffff 0%, #eff6ff 48%, #fef3c7 100%)",
                "badge_label": "CHÀO NĂM MỚI • RỰC RỠ THÀNH CÔNG",
                "banner_tagline": "Đêm Hội Chuyển Giao — Rực rỡ sắc vàng Bảo Long hướng tới tương lai",
                "particle_effect": "fireworks",
                "particle_density": 48,
                "particle_speed": 1.15,
            },
            {
                "code": "winter_fest",
                "name": "Mùa Đông / Giáng Sinh — Tuyết Trắng & Ánh Kim",
                "season_type": "winter",
                "priority": 4,
                "start_month": 11,
                "start_day": 16,
                "end_month": 1,
                "end_day": 14,
                "primary_color": "#146187",
                "secondary_color": "#004078",
                "accent_gold_start": "#e0c25c",
                "accent_gold_end": "#a88742",
                "surface_tint": "#f1f5f9",
                "hero_bg_gradient": "linear-gradient(135deg, #ffffff 0%, #eff6ff 55%, #faf6eb 100%)",
                "badge_label": "MÙA ĐÔNG ẤM ÁP • TRI ÂN KHÁCH HÀNG",
                "banner_tagline": "Mùa Lễ Hội An Lành — Bảo Long Đồng Hành & Chia Sẻ Niềm Tin",
                "particle_effect": "snowflakes",
                "particle_density": 46,
                "particle_speed": 0.95,
            },
            {
                "code": "default",
                "name": "Chuẩn BCTN 2025 Luxury (Lưới Tinh Cầu)",
                "season_type": "standard",
                "priority": 99,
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
                "badge_label": "BẢO LONG • SẮC VÀNG TRI ÂN 2025",
                "banner_tagline": "Đồng hành — Đồng chia sẻ | Giao diện Chuẩn Báo Long 2025",
                "particle_effect": "constellation",
                "particle_density": 44,
                "particle_speed": 1.0,
            },
        ]
        default_theme_obj = None
        for theme_data in seasonal_themes:
            obj, _ = SeasonalTheme.objects.get_or_create(
                code=theme_data["code"],
                defaults=theme_data,
            )
            if theme_data["code"] == "default":
                default_theme_obj = obj

        if not SiteSetting.objects.exists():
            SiteSetting.objects.create(manual_theme=default_theme_obj)
        else:
            setting = SiteSetting.objects.first()
            if setting:
                updated_fields = []
                if not setting.manual_theme_id and default_theme_obj:
                    setting.manual_theme = default_theme_obj
                    updated_fields.append("manual_theme")
                if setting.phone == "+84 028 3823 9219":
                    setting.phone = "+84 28 3823 9219"
                    updated_fields.append("phone")
                if updated_fields:
                    setting.save(update_fields=updated_fields)

        slides = [
            ("BẢO HIỂM HÀNG HOÁ", "Vững chãi trên mỗi hành trình xuất nhập khẩu", "Doanh nghiệp", "blue", 1),
            ("BẢO HIỂM SỨC KHỎE TOÀN DIỆN", "Golden Health — Bảo vệ gia đình trước rủi ro y tế", "Cá nhân", "navy", 2),
            ("BẢO HIỂM XE Ô TÔ", "An tâm vững tay lái trên mọi cung đường", "Xe cơ giới", "teal", 3),
            ("BẢO HIỂM BẢO TÂM AN", "Đăng ký trực tuyến chỉ trong 3 bước, tính phí tức thì", "Trực tuyến", "gold", 4),
        ]
        for title, sub, badge, theme, order in slides:
            BannerSlide.objects.get_or_create(
                title=title,
                defaults={"subtitle": sub, "badge": badge, "gradient_theme": theme, "order": order},
            )

        awards = [
            (2025, "Top 10 Doanh nghiệp Bảo hiểm Phi nhân thọ uy tín 2025", "Vietnam Report", "Ghi nhận năng lực tài chính và uy tín dịch vụ khách hàng."),
            (2024, "Thương hiệu Bảo hiểm Tiêu biểu 2024", "Hiệp hội Bảo hiểm", "Đóng góp tích cực cho thị trường bảo hiểm phi nhân thọ."),
            (2023, "Top 500 Doanh nghiệp lớn nhất Việt Nam (VNR500)", "VNR", "Duy trì tăng trưởng ổn định trên toàn hệ thống."),
            (2022, "Doanh nghiệp Chuyển đổi số tiêu biểu", "Hiệp hội Phần mềm", "Triển khai cổng tra cứu GCNBH và kênh Bảo Tâm An trực tuyến."),
        ]
        for idx, (yr, title, issuer, desc) in enumerate(awards, start=1):
            Award.objects.get_or_create(
                year=yr,
                title=title,
                defaults={"issuer": issuer, "description": desc, "order": idx},
            )

        quick_links = [
            ("Tư vấn 24/7", "Gọi ngay hotline để được tư vấn", "1900 545517", "tel:1900545517", 1),
            ("Hợp tác kinh doanh", "Click vào đây để đăng ký ngay", "Đăng ký làm đại lý", "/dai-ly/", 2),
            ("Hệ thống chi nhánh", "Xem thêm hệ thống mạng lưới", "Mạng lưới", "/mang-luoi/", 3),
            ("Hỗ trợ trực tuyến", "Liên hệ với chúng tôi để được tư vấn", "Liên hệ", "/lien-he/", 4),
        ]
        for title, sub, btn, url, order in quick_links:
            QuickLink.objects.get_or_create(
                title=title,
                defaults={"subtitle": sub, "button_label": btn, "target_url": url, "order": order},
            )

    def _seed_products_and_orders(self):
        cat_pers, _ = ProductCategory.objects.get_or_create(
            slug="san-pham-ca-nhan",
            defaults={"group_type": "ca-nhan", "name": "Sản phẩm cá nhân", "description": "Giải pháp bảo vệ sức khỏe, tài sản và phương tiện cho cá nhân.", "order": 1},
        )
        corp_groups = [
            ("hang-hai", "Bảo hiểm Hàng hải", "Bảo hiểm thân tàu, trách nhiệm chủ tàu và rủi ro hàng hải.", 1),
            ("ky-thuat", "Bảo hiểm Kỹ thuật", "Bảo hiểm mọi rủi ro xây dựng, lắp đặt và máy móc thiết bị.", 2),
            ("trach-nhiem", "Bảo hiểm Trách nhiệm", "Trách nhiệm công cộng, trách nhiệm sản phẩm và nghề nghiệp.", 3),
            ("tai-san", "Bảo hiểm Tài sản", "Cháy nổ bắt buộc, mọi rủi ro tài sản và gián đoạn kinh doanh.", 4),
            ("nong-nghiep", "Bảo hiểm Nông nghiệp", "Bảo vệ mùa màng, cây trồng và vật nuôi.", 5),
            ("hang-hoa-xnk", "Bảo hiểm Hàng hóa xuất nhập khẩu", "Bảo hiểm hàng hóa vận chuyển đường biển, hàng không và bộ.", 6),
        ]
        corp_cats = {}
        for slug, name, desc, order in corp_groups:
            corp_cats[slug], _ = ProductCategory.objects.get_or_create(
                slug=slug,
                defaults={"group_type": "doanh-nghiep", "name": name, "description": desc, "order": order},
            )

        personal_items = [
            ("bao-hiem-suc-khoe-toan-dien", "Bảo hiểm Sức khỏe toàn diện (Golden Health)", "Bảo vệ chi phí khám chữa bệnh nội trú, ngoại trú và nha khoa.", True, False, 1),
            ("bao-hiem-suc-khoe-cao-cap", "Bảo hiểm Sức khỏe cao cấp", "Chương trình bảo hiểm y tế cao cấp phạm vi rộng.", True, False, 2),
            ("bao-hiem-xe-hai-banh", "Bảo hiểm Xe hai bánh", "TNDS bắt buộc và bảo hiểm vật chất xe máy.", True, False, 3),
            ("bao-hiem-xe-o-to", "Bảo hiểm Xe ô tô", "Bảo hiểm TNDS bắt buộc và vật chất thân vỏ xe ô tô.", True, False, 4),
            ("bao-hiem-nha-tu-nhan", "Bảo hiểm Nhà tư nhân", "Bảo vệ ngôi nhà và tài sản bên trong trước cháy nổ, thiên tai.", True, False, 5),
            ("bao-hiem-tai-nan-con-nguoi", "Bảo hiểm Tai nạn con người", "Chi trả quyền lợi thương tật, tử vong do tai nạn 24/24.", True, False, 6),
            ("bao-hiem-du-lich", "Bảo hiểm Du lịch quốc tế", "Bảo vệ chi phí y tế, hành lý và chuyến bay khi đi nước ngoài.", True, False, 7),
            ("bao-hiem-bao-tam-an", "Bảo hiểm Bảo Tâm An", "Sản phẩm bảo vệ trực tuyến đăng ký nhanh qua cổng Bảo Tâm An.", False, True, 8),
            ("bao-hiem-an-ninh-mang", "Bảo hiểm An ninh mạng Cá nhân", "Bảo vệ giao dịch trực tuyến và dữ liệu cá nhân.", False, False, 9),
            ("bao-hiem-hang-tieu-dung", "Bảo hiểm Hàng tiêu dùng", "Bảo vệ hàng hóa tiêu dùng thiết yếu.", False, False, 10),
        ]
        for slug, name, summary, featured, is_bta, order in personal_items:
            prod, _ = Product.objects.get_or_create(
                slug=slug,
                defaults={
                    "category": cat_pers,
                    "name": name,
                    "summary": summary,
                    "insured_object": "Công dân Việt Nam và người nước ngoài cư trú hợp pháp tại Việt Nam.",
                    "coverage_scope": "Chi trả quyền lợi theo hạn mức gói bảo hiểm đã lựa chọn.",
                    "exclusions": "Hành vi cố ý, vi phạm pháp luật hoặc sử dụng chất kích thích.",
                    "claim_guide": "Liên hệ Hotline 1900 545517 và nộp hồ sơ theo hướng dẫn mục Bồi thường.",
                    "reference_fee_note": "Mức phí tham khảo từ 3.500đ/ngày (Bronze) đến 11.800đ/ngày (Diamond)." if "suc-khoe" in slug else "",
                    "is_featured": featured,
                    "is_online_bta": is_bta,
                    "order": order,
                },
            )
            if slug == "bao-hiem-suc-khoe-toan-dien" and not prod.benefit_tabs.exists():
                ProductBenefitTab.objects.create(
                    product=prod,
                    title="Chương trình chính",
                    content="5 gói linh hoạt: Bronze (100 triệu), Silver (150 triệu), Gold (250 triệu), Platinum (400 triệu), Diamond (500 triệu).",
                    order=1,
                )
                ProductBenefitTab.objects.create(
                    product=prod,
                    title="Thủ tục yêu cầu bồi thường",
                    content="Bước 1: Thông báo qua 1900 545517 -> Bước 2: Chuẩn bị chứng từ y tế -> Bước 3: Nhận chi trả trong 15 ngày làm việc.",
                    order=2,
                )
            if not prod.faqs.exists() and slug in {"bao-hiem-xe-o-to", "bao-hiem-suc-khoe-toan-dien"}:
                ProductFAQ.objects.create(
                    product=prod,
                    question="Thời gian chờ áp dụng đối với quyền lợi bảo hiểm là bao lâu?",
                    answer="Tai nạn: 0 ngày; Bệnh thông thường: 30 ngày; Thai sản/Bệnh đặc biệt: 365 ngày theo quy tắc sản phẩm.",
                    order=1,
                )
                ProductFAQ.objects.create(
                    product=prod,
                    question="Khách hàng có thể tra cứu Giấy chứng nhận bảo hiểm ở đâu?",
                    answer="Quý khách truy cập mục Cổng tra cứu -> Tra cứu thông tin GCNBH ngay trên thanh menu.",
                    order=2,
                )

        corp_items = [
            ("tai-san", "bao-hiem-chay-no-bat-buoc", "Bảo hiểm cháy nổ bắt buộc", "Bảo hiểm bắt buộc theo Nghị định về PCCC cho cơ sở doanh nghiệp.", False),
            ("tai-san", "bao-hiem-moi-rui-ro-tai-san", "Bảo hiểm mọi rủi ro tài sản", "Bảo vệ nhà xưởng, máy móc và hàng tồn kho doanh nghiệp.", False),
            ("hang-hoa-xnk", "bao-hiem-hang-hoa-xnk", "Bảo hiểm Hàng hóa xuất nhập khẩu", "Bảo vệ hàng hóa vận chuyển quốc tế theo điều kiện ICC A/B/C.", True),
            ("nong-nghiep", "bao-hiem-nong-nghiep-sp", "Bảo hiểm Nông nghiệp", "Hỗ trợ nông hộ và hợp tác xã trước rủi ro thiên tai, dịch bệnh.", True),
            ("hang-hai", "bao-hiem-than-tau", "Bảo hiểm Thân tàu biển", "Bảo hiểm rủi ro hàng hải cho đội tàu vận tải.", False),
            ("ky-thuat", "bao-hiem-xay-dung", "Bảo hiểm Mọi rủi ro Xây dựng", "Bảo vệ công trình dân dụng và công nghiệp trong thời gian thi công.", False),
            ("trach-nhiem", "bao-hiem-trach-nhiem-cong-cong", "Bảo hiểm Trách nhiệm công cộng", "Bồi thường trách nhiệm pháp lý đối với bên thứ ba.", False),
        ]
        for idx, (cat_slug, slug, name, summary, featured) in enumerate(corp_items, start=1):
            Product.objects.get_or_create(
                slug=slug,
                defaults={
                    "category": corp_cats[cat_slug],
                    "name": name,
                    "summary": summary,
                    "insured_object": "Tổ chức, doanh nghiệp hoạt động hợp pháp tại Việt Nam.",
                    "coverage_scope": "Bồi thường thiệt hại vật chất trực tiếp thuộc phạm vi hợp đồng.",
                    "exclusions": "Chiến tranh, hao mòn tự nhiên, lỗi cố ý của người được bảo hiểm.",
                    "claim_guide": "Thông báo tổn thất ngay cho Bảo Long qua 1900 545517 để giám định hiện trường.",
                    "is_featured": featured,
                    "order": 20 + idx,
                },
            )

        disclosures = [
            ("online", "Danh sách kênh phân phối Sản phẩm trên môi trường mạng", "Bao gồm website chính thức, cổng Bảo Tâm An và các đối tác thương mại điện tử/ví điện tử liên kết.", date(2026, 7, 1)),
            ("new-product", "Công bố Quy tắc Bảo hiểm Xe cơ giới cập nhật 2026", "Áp dụng theo quy định mới về bảo hiểm bắt buộc TNDS chủ xe cơ giới.", date(2026, 6, 15)),
            ("new-product", "Công bố Sản phẩm Bảo hiểm An ninh mạng Cá nhân", "Bảo vệ rủi ro lừa đảo chuyển khoản và đánh cắp danh tính.", date(2026, 3, 10)),
        ]
        for dtype, title, summary, pdate in disclosures:
            ProductDisclosure.objects.get_or_create(
                title=title,
                defaults={"disclosure_type": dtype, "summary": summary, "published_date": pdate},
            )

        plans = [
            ("BASIC_10", "Gói cơ bản 10", 10_000_000, 45_000, 480_000, "Quyền lợi tai nạn & hỗ trợ nằm viện cơ bản.", 1),
            ("BASIC_25", "Gói cơ bản 25", 25_000_000, 75_000, 820_000, "Tăng cường hạn mức phẫu thuật và điều trị nội trú.", 2),
            ("BASIC_30", "Gói cơ bản 30", 30_000_000, 95_000, 1_050_000, "Bảo vệ mở rộng cho cá nhân và gia đình.", 3),
            ("STD_25", "Gói tiêu chuẩn 25", 50_000_000, 135_000, 1_500_000, "Gói tiêu chuẩn toàn diện nhiều quyền lợi ưu tiên.", 4),
        ]
        for code, name, limit, mfee, yfee, desc, order in plans:
            InsurancePlan.objects.get_or_create(
                code=code,
                defaults={
                    "name": name,
                    "coverage_limit": limit,
                    "monthly_fee": mfee,
                    "yearly_fee": yfee,
                    "description": desc,
                    "order": order,
                },
            )

    def _seed_claims_and_lookup(self):
        guides = [
            (
                "suc-khoe-du-lich",
                "Bảo hiểm Sức khỏe, Du lịch",
                "Hướng dẫn hồ sơ khám chữa bệnh, bảo lãnh viện phí và tai nạn du lịch.",
                [
                    ("BM 01/QT-CN-01", "Giấy yêu cầu trả tiền bảo hiểm sức khỏe"),
                    ("BM 02/QT-CN-01", "Bảng kê chi tiết chi phí y tế"),
                    ("BM 03/QT-CN-01", "Giấy ủy quyền nhận tiền bảo hiểm"),
                    ("BM 19/QT-CN-01", "Bản tường trình tai nạn cá nhân"),
                ],
            ),
            (
                "xe-co-gioi",
                "Bảo hiểm Xe cơ giới",
                "Hướng dẫn xử lý tai nạn giao thông, giám định tổn thất và sửa chữa xe.",
                [
                    ("BM 04/QT-GĐBT-08", "Thông báo tai nạn và yêu cầu bồi thường xe cơ giới"),
                ],
            ),
            (
                "hang-hoa",
                "Bảo hiểm Hàng hóa",
                "Hướng dẫn lập biên bản giám định tổn thất hàng hóa xuất nhập khẩu.",
                [("BM-HH-01", "Thông báo tổn thất và yêu cầu giám định hàng hóa")],
            ),
            (
                "tau-thuyen",
                "Bảo hiểm Tàu thuyền",
                "Quy trình thông báo sự cố hàng hải và hồ sơ khiếu nại thân tàu.",
                [("BM-TT-01", "Báo cáo tai nạn tàu thuyền")],
            ),
            (
                "tai-san-ky-thuat",
                "Bảo hiểm Tài sản Kỹ thuật",
                "Quy trình giám định hiện trường cháy nổ và tổn thất công trình.",
                [("BM-TS-01", "Thư khiếu nại bồi thường tài sản kỹ thuật")],
            ),
        ]
        for idx, (slug, title, summary, forms) in enumerate(guides, start=1):
            guide, _ = ClaimGuide.objects.update_or_create(
                slug=slug,
                defaults={
                    "title": title,
                    "summary": summary,
                    "effective_date": date(2026, 7, 1),
                    "steps_content": "1. Thông báo tổn thất ngay qua Hotline 1900 545517.\n2. Chuẩn bị và nộp đầy đủ hồ sơ chứng từ.\n3. Thẩm định hồ sơ.\n4. Thông báo kết quả và chi trả bồi thường.",
                    "documents_required": "- Giấy yêu cầu bồi thường\n- Bản sao Giấy chứng nhận bảo hiểm\n- Hóa đơn tài chính / Biên bản giám định liên quan.",
                    "order": idx,
                },
            )
            if slug == "xe-co-gioi":
                ClaimFormFile.objects.filter(guide=guide, form_code="BM04").delete()
            for f_idx, (fcode, ftitle) in enumerate(forms, start=1):
                ClaimFormFile.objects.update_or_create(
                    guide=guide,
                    form_code=fcode,
                    defaults={"title": ftitle, "order": f_idx},
                )

        if not ClaimRequest.objects.filter(phone="0901234567").exists():
            ClaimRequest.objects.create(
                claim_code="BT-20261202-0001",
                full_name="Nguyễn Văn Mẫu",
                phone="0901234567",
                email="mau@example.com",
                policy_number="BL-XC-2026-001",
                title="Yêu cầu bồi thường va quẹt nhẹ xe ô tô",
                content="Đã báo tổng đài 1900 545517 và gửi ảnh hiện trường.",
                status="reviewing",
            )

        PolicyCertificate.objects.get_or_create(
            cert_number="BL-XC-2026-001",
            defaults={
                "cert_type": "vehicle",
                "holder_name": "Nguyễn Văn An",
                "license_plate": "51H-12345",
                "chassis_number": "RLH1234567890",
                "engine_number": "ENG987654",
                "product_name": "Bảo hiểm Xe ô tô (TNDS + Vật chất)",
                "valid_from": date(2026, 1, 1),
                "valid_to": date(2027, 1, 1),
            },
        )
        PolicyCertificate.objects.get_or_create(
            cert_number="BL-CN-2026-001",
            defaults={
                "cert_type": "person",
                "holder_name": "Trần Thị Bình",
                "id_type": "CCCD/CMND",
                "id_number": "079099001122",
                "product_name": "Bảo hiểm Sức khỏe toàn diện Golden Health",
                "valid_from": date(2026, 2, 1),
                "valid_to": date(2027, 2, 1),
            },
        )
        PaymentRecord.objects.get_or_create(
            contract_number="HD-2026-001",
            lookup_code="PAY-2026-001",
            defaults={
                "holder_name": "Nguyễn Văn An",
                "amount": 5_500_000,
                "paid_at": timezone.now(),
                "status": "Đã thanh toán",
            },
        )

    def _seed_network_hr_investors(self):
        # 25 Network Provinces (with branches) + 9 additional Provinces = 34 Provinces for Agent Registration
        provinces_data = [
            ("TP. Hồ Chí Minh", 1, ["Phường Tân Định", "Phường Bến Thành", "Phường Sài Gòn", "Phường An Đông"]),
            ("Thành phố Hà Nội", 2, ["Phường Cửa Nam", "Phường Hoàn Kiếm", "Phường Ba Đình"]),
            ("Thành phố Đà Nẵng", 3, ["Phường Hải Châu", "Phường Thanh Khê"]),
            ("Thành phố Cần Thơ", 4, ["Phường Ninh Kiều", "Phường Cái Răng"]),
            ("Thành phố Huế", 5, ["Phường Thuận Hóa", "Phường Phú Xuân"]),
            ("Thành phố Hải Phòng", 6, ["Phường Hồng Bàng", "Phường Ngô Quyền"]),
            ("Tỉnh An Giang", 7, ["Phường Long Xuyên", "Phường Châu Đốc"]),
            ("Tỉnh Bắc Ninh", 8, ["Phường Kinh Bắc", "Phường Võ Cường"]),
            ("Tỉnh Cà Mau", 9, ["Phường An Xuyên", "Phường Tân Thành"]),
            ("Tỉnh Đắk Lắk", 10, ["Phường Buôn Ma Thuột", "Phường Tân Lập"]),
            ("Tỉnh Đồng Nai", 11, ["Phường Trấn Biên", "Phường Tam Hiệp"]),
            ("Tỉnh Đồng Tháp", 12, ["Phường Cao Lãnh", "Phường Mỹ Tho"]),
            ("Tỉnh Gia Lai", 13, ["Phường Pleiku", "Phường Quy Nhơn"]),
            ("Tỉnh Hưng Yên", 14, ["Phường Phố Hiến", "Phường Thái Bình"]),
            ("Tỉnh Khánh Hòa", 15, ["Phường Nha Trang", "Phường Bắc Nha Trang"]),
            ("Tỉnh Lâm Đồng", 16, ["Phường Xuân Hương - Đà Lạt", "Phường Phan Thiết"]),
            ("Tỉnh Nghệ An", 17, ["Phường Trường Vinh", "Phường Thành Vinh"]),
            ("Tỉnh Ninh Bình", 18, ["Phường Hoa Lư", "Phường Nam Định"]),
            ("Tỉnh Phú Thọ", 19, ["Phường Việt Trì", "Phường Vĩnh Phúc"]),
            ("Tỉnh Quảng Ngãi", 20, ["Phường Cẩm Thành", "Phường Nghĩa Lộ"]),
            ("Tỉnh Quảng Ninh", 21, ["Phường Hạ Long", "Phường Bãi Cháy"]),
            ("Tỉnh Quảng Trị", 22, ["Phường Đông Hà", "Phường Đồng Hới"]),
            ("Tỉnh Tây Ninh", 23, ["Phường Tân Ninh", "Phường Long An"]),
            ("Tỉnh Thái Nguyên", 24, ["Phường Phan Đình Phùng", "Phường Quyết Thắng"]),
            ("Tỉnh Thanh Hóa", 25, ["Phường Hạc Thành", "Phường Quảng Phú"]),
            # 9 additional provinces so Agent Registration exposes full 34 provinces while Network exposes 25
            ("Tỉnh Cao Bằng", 26, ["Phường Thục Phán", "Phường Nùng Trí Cao"]),
            ("Tỉnh Điện Biên", 27, ["Phường Điện Biên Phủ", "Phường Mường Thanh"]),
            ("Tỉnh Hà Tĩnh", 28, ["Phường Thành Sen", "Phường Trần Phú"]),
            ("Tỉnh Lai Châu", 29, ["Phường Tân Phong", "Phường Đoàn Kết"]),
            ("Tỉnh Lạng Sơn", 30, ["Phường Lương Văn Tri", "Phường Đông Kinh"]),
            ("Tỉnh Lào Cai", 31, ["Phường Lào Cai", "Phường Yên Bái"]),
            ("Tỉnh Sơn La", 32, ["Phường Tô Hiệu", "Phường Chiềng Cơi"]),
            ("Tỉnh Tuyên Quang", 33, ["Phường Minh Xuân", "Phường Hà Giang 1"]),
            ("Tỉnh Vĩnh Long", 34, ["Phường Long Châu", "Phường Trà Vinh"]),
        ]
        prov_map = {}
        for pname, order, wards in provinces_data:
            prov, _ = Province.objects.update_or_create(
                name=pname, defaults={"order": order}
            )
            prov_map[pname] = prov
            for wname in wards:
                Ward.objects.get_or_create(province=prov, name=wname)

        branches_data = [
            # HQ + 4 HCMC units
            ("Trụ sở chính Bảo Long", "TP. Hồ Chí Minh", "Phường Tân Định", "185 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh", "+84 28 3823 9219", True, 10.788912, 106.696281),
            ("Bảo Long TP. Hồ Chí Minh", "TP. Hồ Chí Minh", "Phường Bến Thành", "50Bis-52 Phạm Hồng Thái, Phường Bến Thành, TP. Hồ Chí Minh", "028.3824.5555", False, 10.771234, 106.694512),
            ("Bảo Long Sài Gòn", "TP. Hồ Chí Minh", "Phường Sài Gòn", "Số 28 Tôn Đức Thắng, Phường Sài Gòn, TP. Hồ Chí Minh", "028.3822.1188", False, 10.776889, 106.706102),
            ("Bảo Long Gia Định", "TP. Hồ Chí Minh", "Phường Tân Định", "187 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh", "028.3829.6699", False, 10.789105, 106.696480),
            ("Bảo Long Chợ Lớn", "TP. Hồ Chí Minh", "Phường An Đông", "112 An Dương Vương, Phường An Đông, TP. Hồ Chí Minh", "028.3835.7788", False, 10.758420, 106.671310),
            # Exact 5 Hanoi branches at 49 Ngô Quyền, Phường Cửa Nam
            ("Bảo Long Hà Nội", "Thành phố Hà Nội", "Phường Cửa Nam", "Tầng 2 và tầng 3, số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "02437629070", False, 21.022145, 105.853120),
            ("Bảo Long Thủ Đô", "Thành phố Hà Nội", "Phường Cửa Nam", "Tầng 3, số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "02437824330", False, 21.022160, 105.853140),
            ("Bảo Long Thăng Long", "Thành phố Hà Nội", "Phường Cửa Nam", "Tầng 2, số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "02471086033", False, 21.022175, 105.853160),
            ("Sở Giao dịch Miền Bắc", "Thành phố Hà Nội", "Phường Cửa Nam", "Tầng 1, số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "0244450108", False, 21.022190, 105.853180),
            ("Bảo Long Đông Đô", "Thành phố Hà Nội", "Phường Cửa Nam", "Tầng 5, số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "02466641786", False, 21.022205, 105.853200),
            # Major regional & provincial member companies (48 total across 25 provinces)
            ("Bảo Long Đà Nẵng", "Thành phố Đà Nẵng", "Phường Hải Châu", "Số 218 Bạch Đằng, Phường Hải Châu, Thành phố Đà Nẵng", "0236.3888.999", False, 16.060100, 108.224200),
            ("Bảo Long Sông Hàn", "Thành phố Đà Nẵng", "Phường Thanh Khê", "Số 142 Điện Biên Phủ, Phường Thanh Khê, Thành phố Đà Nẵng", "0236.3651.888", False, 16.066320, 108.198410),
            ("Bảo Long Cần Thơ", "Thành phố Cần Thơ", "Phường Ninh Kiều", "Số 68 Đại lộ Hòa Bình, Phường Ninh Kiều, Thành phố Cần Thơ", "0292.3812.777", False, 10.034185, 105.787582),
            ("Bảo Long Tây Đô", "Thành phố Cần Thơ", "Phường Cái Răng", "Số 24 Quang Trung, Phường Cái Răng, Thành phố Cần Thơ", "0292.3845.222", False, 10.008210, 105.764190),
            ("Bảo Long Huế", "Thành phố Huế", "Phường Thuận Hóa", "Số 15 Lê Lợi, Phường Thuận Hóa, Thành phố Huế", "0234.3826.789", False, 16.463713, 107.590866),
            ("Bảo Long Cố Đô", "Thành phố Huế", "Phường Phú Xuân", "Số 32 Trần Hưng Đạo, Phường Phú Xuân, Thành phố Huế", "0234.3531.666", False, 16.469410, 107.581220),
            ("Bảo Long Hải Phòng", "Thành phố Hải Phòng", "Phường Hồng Bàng", "Số 45 Điện Biên Phủ, Phường Hồng Bàng, Thành phố Hải Phòng", "0225.3842.555", False, 20.858864, 106.683463),
            ("Bảo Long Đất Cảng", "Thành phố Hải Phòng", "Phường Ngô Quyền", "Số 88 Lê Lợi, Phường Ngô Quyền, Thành phố Hải Phòng", "0225.3621.444", False, 20.852910, 106.695120),
            ("Bảo Long An Giang", "Tỉnh An Giang", "Phường Long Xuyên", "Số 102 Trần Hưng Đạo, Phường Long Xuyên, Tỉnh An Giang", "0296.3843.210", False, 10.386390, 105.435180),
            ("Bảo Long Châu Đốc", "Tỉnh An Giang", "Phường Châu Đốc", "Số 28 Quang Trung, Phường Châu Đốc, Tỉnh An Giang", "0296.3567.890", False, 10.701420, 105.114910),
            ("Bảo Long Bắc Ninh", "Tỉnh Bắc Ninh", "Phường Kinh Bắc", "Số 18 Lý Thái Tổ, Phường Kinh Bắc, Tỉnh Bắc Ninh", "0222.3821.555", False, 21.186080, 106.076310),
            ("Bảo Long Kinh Bắc", "Tỉnh Bắc Ninh", "Phường Võ Cường", "Số 55 Nguyễn Đăng Đạo, Phường Võ Cường, Tỉnh Bắc Ninh", "0222.3854.111", False, 21.174210, 106.062840),
            ("Bảo Long Cà Mau", "Tỉnh Cà Mau", "Phường An Xuyên", "Số 72 Phan Ngọc Hiển, Phường An Xuyên, Tỉnh Cà Mau", "0290.3831.999", False, 9.176820, 105.152420),
            ("Bảo Long Đất Mũi", "Tỉnh Cà Mau", "Phường Tân Thành", "Số 14 Hùng Vương, Phường Tân Thành, Tỉnh Cà Mau", "0290.3551.333", False, 9.181900, 105.161050),
            ("Bảo Long Đắk Lắk", "Tỉnh Đắk Lắk", "Phường Buôn Ma Thuột", "Số 40 Nguyễn Tất Thành, Phường Buôn Ma Thuột, Tỉnh Đắk Lắk", "0262.3852.666", False, 12.666670, 108.037750),
            ("Bảo Long Tây Nguyên", "Tỉnh Đắk Lắk", "Phường Tân Lập", "Số 96 Lê Duẩn, Phường Tân Lập, Tỉnh Đắk Lắk", "0262.3819.777", False, 12.671900, 108.046200),
            ("Bảo Long Đồng Nai", "Tỉnh Đồng Nai", "Phường Trấn Biên", "Số 120 Hà Huy Giáp, Phường Trấn Biên, Tỉnh Đồng Nai", "0251.3822.444", False, 10.946500, 106.822900),
            ("Bảo Long Biên Hòa", "Tỉnh Đồng Nai", "Phường Tam Hiệp", "Số 85 Phạm Văn Thuận, Phường Tam Hiệp, Tỉnh Đồng Nai", "0251.3881.999", False, 10.955120, 106.844210),
            ("Bảo Long Đồng Tháp", "Tỉnh Đồng Tháp", "Phường Cao Lãnh", "Số 30 Nguyễn Huệ, Phường Cao Lãnh, Tỉnh Đồng Tháp", "0277.3851.222", False, 10.459200, 105.632900),
            ("Bảo Long Tiền Giang", "Tỉnh Đồng Tháp", "Phường Mỹ Tho", "Số 64 Ấp Bắc, Phường Mỹ Tho, Tỉnh Đồng Tháp", "0273.3872.888", False, 10.360040, 106.359960),
            ("Bảo Long Gia Lai", "Tỉnh Gia Lai", "Phường Pleiku", "Số 25 Hùng Vương, Phường Pleiku, Tỉnh Gia Lai", "0269.3824.111", False, 13.983330, 108.000000),
            ("Bảo Long Bình Định", "Tỉnh Gia Lai", "Phường Quy Nhơn", "Số 110 Lê Hồng Phong, Phường Quy Nhơn, Tỉnh Gia Lai", "0256.3829.555", False, 13.776480, 109.223670),
            ("Bảo Long Hưng Yên", "Tỉnh Hưng Yên", "Phường Phố Hiến", "Số 48 Nguyễn Văn Linh, Phường Phố Hiến, Tỉnh Hưng Yên", "0221.3862.444", False, 20.646370, 106.051120),
            ("Bảo Long Thái Bình", "Tỉnh Hưng Yên", "Phường Thái Bình", "Số 92 Lý Bôn, Phường Thái Bình, Tỉnh Hưng Yên", "0227.3831.777", False, 20.446340, 106.336580),
            ("Bảo Long Khánh Hòa", "Tỉnh Khánh Hòa", "Phường Nha Trang", "Số 54 Thái Nguyên, Phường Nha Trang, Tỉnh Khánh Hòa", "0258.3814.888", False, 12.245070, 109.194320),
            ("Bảo Long Miền Trung", "Tỉnh Khánh Hòa", "Phường Bắc Nha Trang", "Số 168 Đường 2/4, Phường Bắc Nha Trang, Tỉnh Khánh Hòa", "0258.3832.111", False, 12.265100, 109.188500),
            ("Bảo Long Lâm Đồng", "Tỉnh Lâm Đồng", "Phường Xuân Hương - Đà Lạt", "Số 12 Trần Phú, Phường Xuân Hương - Đà Lạt, Tỉnh Lâm Đồng", "0263.3828.999", False, 11.940419, 108.458313),
            ("Bảo Long Bình Thuận", "Tỉnh Lâm Đồng", "Phường Phan Thiết", "Số 75 Trần Hưng Đạo, Phường Phan Thiết, Tỉnh Lâm Đồng", "0252.3824.666", False, 10.928890, 108.102080),
            ("Bảo Long Nghệ An", "Tỉnh Nghệ An", "Phường Trường Vinh", "Số 62 Quang Trung, Phường Trường Vinh, Tỉnh Nghệ An", "0238.3845.333", False, 18.679580, 105.681330),
            ("Bảo Long Bắc Miền Trung", "Tỉnh Nghệ An", "Phường Thành Vinh", "Số 88 Lê Lợi, Phường Thành Vinh, Tỉnh Nghệ An", "0238.3562.999", False, 18.685210, 105.677410),
            ("Bảo Long Ninh Bình", "Tỉnh Ninh Bình", "Phường Hoa Lư", "Số 36 Trần Hưng Đạo, Phường Hoa Lư, Tỉnh Ninh Bình", "0229.3873.444", False, 20.250610, 105.974450),
            ("Bảo Long Nam Định", "Tỉnh Ninh Bình", "Phường Nam Định", "Số 58 Trần Phú, Phường Nam Định, Tỉnh Ninh Bình", "0228.3849.222", False, 20.420000, 106.168330),
            ("Bảo Long Phú Thọ", "Tỉnh Phú Thọ", "Phường Việt Trì", "Số 140 Hùng Vương, Phường Việt Trì, Tỉnh Phú Thọ", "0210.3846.555", False, 21.322740, 105.401980),
            ("Bảo Long Quảng Ngãi", "Tỉnh Quảng Ngãi", "Phường Cẩm Thành", "Số 84 Quang Trung, Phường Cẩm Thành, Tỉnh Quảng Ngãi", "0255.3823.777", False, 15.120470, 108.792320),
            ("Bảo Long Quảng Ninh", "Tỉnh Quảng Ninh", "Phường Hạ Long", "Số 19 Lê Thánh Tông, Phường Hạ Long, Tỉnh Quảng Ninh", "0203.3825.888", False, 20.950450, 107.073360),
            ("Bảo Long Quảng Trị", "Tỉnh Quảng Trị", "Phường Đông Hà", "Số 42 Hùng Vương, Phường Đông Hà, Tỉnh Quảng Trị", "0233.3854.111", False, 16.816250, 107.100310),
            ("Bảo Long Tây Ninh", "Tỉnh Tây Ninh", "Phường Tân Ninh", "Số 60 Cách Mạng Tháng Tám, Phường Tân Ninh, Tỉnh Tây Ninh", "0276.3827.333", False, 11.310040, 106.098280),
            ("Bảo Long Thái Nguyên", "Tỉnh Thái Nguyên", "Phường Phan Đình Phùng", "Số 28 Lương Ngọc Quyến, Phường Phan Đình Phùng, Tỉnh Thái Nguyên", "0208.3855.666", False, 21.594220, 105.848170),
            ("Bảo Long Thanh Hóa", "Tỉnh Thanh Hóa", "Phường Hạc Thành", "Số 90 Đại lộ Lê Lợi, Phường Hạc Thành, Tỉnh Thanh Hóa", "0237.3851.999", False, 19.806690, 105.785180),
        ]
        for bname, pname, wname, addr, phone, is_hq, lat, lng in branches_data:
            prov = prov_map[pname]
            ward = Ward.objects.filter(province=prov, name=wname).first()
            Branch.objects.update_or_create(
                name=bname,
                defaults={
                    "province": prov,
                    "ward": ward,
                    "address": addr,
                    "phone": phone,
                    "hotline": "1900 545517",
                    "is_headquarters": is_hq,
                    "latitude": lat,
                    "longitude": lng,
                },
            )

        # 5 exact open job positions (01-05, deadline 31/12/2026) matching production website & TC-HR-01
        JobPosting.objects.filter(
            title__in=[
                "Chuyên viên Tái bảo hiểm",
                "Chuyên viên Bồi thường Xe cơ giới",
                "Chuyên viên Khai thác Bảo hiểm Doanh nghiệp",
            ]
        ).update(is_active=False)

        jobs = [
            (
                "Giám đốc Quản lý Rủi ro & Tuân thủ",
                "TP. Hồ Chí Minh",
                "Trụ sở chính — Ban Nhân sự",
                date(2026, 12, 31),
                "Tốt nghiệp Đại học/Thạc sĩ chuyên ngành Tài chính, Bảo hiểm, Quản trị rủi ro hoặc Luật; tối thiểu 5 năm kinh nghiệm quản lý rủi ro/tuân thủ tại doanh nghiệp bảo hiểm.",
                "Xây dựng khung quản trị rủi ro doanh nghiệp, giám sát tuân thủ pháp luật kinh doanh bảo hiểm và báo cáo trực tiếp Hội đồng Quản trị.",
            ),
            (
                "Chuyên viên / Trưởng bộ phận Kế toán Tổng hợp",
                "TP. Hồ Chí Minh",
                "Trụ sở chính — Ban Nhân sự",
                date(2026, 12, 31),
                "Tốt nghiệp Đại học chính quy chuyên ngành Kế toán, Kiểm toán hoặc Tài chính; am hiểu chuẩn mực kế toán doanh nghiệp bảo hiểm phi nhân thọ.",
                "Tổ chức hạch toán tổng hợp, lập báo cáo tài chính định kỳ và phối hợp kiểm toán độc lập toàn Tổng Công ty.",
            ),
            (
                "Giám đốc Công ty Thành viên",
                "Thành phố Hà Nội",
                "Đơn vị thành viên",
                date(2026, 12, 31),
                "Tốt nghiệp Đại học trở lên; tối thiểu 5 năm kinh nghiệm điều hành kinh doanh bảo hiểm phi nhân thọ và phát triển mạng lưới khách hàng.",
                "Điều hành toàn diện hoạt động kinh doanh, khai thác bảo hiểm, quản lý đội ngũ đại lý và chăm sóc khách hàng tại đơn vị thành viên.",
            ),
            (
                "Trưởng phòng Kế toán Tổng hợp",
                "Thành phố Đà Nẵng",
                "Đơn vị thành viên",
                date(2026, 12, 31),
                "Tốt nghiệp Đại học chuyên ngành Kế toán/Tài chính; có chứng chỉ Kế toán trưởng và tối thiểu 3 năm kinh nghiệm quản lý phòng kế toán.",
                "Quản lý công tác kế toán tài chính, kiểm soát chi phí, thu hồi công nợ phí bảo hiểm và báo cáo quản trị tại Công ty thành viên.",
            ),
            (
                "Chuyên viên Quản lý Nghiệp vụ Tài sản Kỹ thuật",
                "TP. Hồ Chí Minh",
                "Trụ sở chính — Ban Nhân sự",
                date(2026, 12, 31),
                "Tốt nghiệp Đại học chuyên ngành Bảo hiểm, Tài chính, Kinh tế hoặc Kỹ thuật; kỹ năng giao tiếp và phân tích rủi ro tốt.",
                "Thẩm định, khai thác hợp đồng bảo hiểm Tài sản - Kỹ thuật và phối hợp giải quyết quyền lợi khách hàng theo phân công.",
            ),
        ]
        for title, loc, sub_unit, dl, req, desc in jobs:
            JobPosting.objects.update_or_create(
                title=title,
                defaults={
                    "location": loc,
                    "submission_unit": sub_unit,
                    "deadline": dl,
                    "year": 2026,
                    "requirements": req,
                    "description": desc,
                    "is_active": True,
                },
            )

        # Investor Documents matching full production year spans:
        # BCTC (2026->2015), BCTN (2025->2017 with bctn2022-2025 microsites),
        # Co dong (2026->2020 - NO sample links), QTRR (2026->2023), Dieu le (14th Amendment)
        ir_docs = [
            # #section-1: Báo cáo tài chính (2026 -> 2015)
            ("bctc", 2026, "Báo cáo tài chính Quý I/2026", date(2026, 4, 28), ""),
            ("bctc", 2025, "Báo cáo tài chính kiểm toán năm 2025", date(2026, 3, 25), ""),
            ("bctc", 2024, "Báo cáo tài chính kiểm toán năm 2024", date(2025, 3, 28), ""),
            ("bctc", 2023, "Báo cáo tài chính kiểm toán năm 2023", date(2024, 3, 29), ""),
            ("bctc", 2022, "Báo cáo tài chính Quý I năm 2022", date(2022, 4, 28), ""),
            ("bctc", 2022, "Báo cáo tài chính kiểm toán năm 2022", date(2023, 3, 30), ""),
            ("bctc", 2021, "Báo cáo tài chính kiểm toán năm 2021", date(2022, 3, 29), ""),
            ("bctc", 2020, "Báo cáo tài chính kiểm toán năm 2020", date(2021, 3, 29), ""),
            ("bctc", 2019, "Báo cáo tài chính kiểm toán năm 2019", date(2020, 3, 30), ""),
            ("bctc", 2018, "Báo cáo tài chính kiểm toán năm 2018", date(2019, 3, 28), ""),
            ("bctc", 2017, "Báo cáo tài chính kiểm toán năm 2017", date(2018, 3, 29), ""),
            ("bctc", 2016, "Báo cáo tài chính kiểm toán năm 2016", date(2017, 3, 30), ""),
            ("bctc", 2015, "Báo cáo tài chính kiểm toán năm 2015", date(2016, 3, 30), ""),
            # #section-2: Báo cáo thường niên (2025 -> 2017; bctn2022-2025 microsites + 2017-2021 PDF)
            ("bctn", 2025, "Báo cáo thường niên Bảo Long năm 2025", date(2026, 4, 15), "https://bctn2025.baolonginsurance.com.vn/index.html"),
            ("bctn", 2024, "Báo cáo thường niên Bảo Long năm 2024", date(2025, 4, 18), "https://bctn2024.baolonginsurance.com.vn/index.html"),
            ("bctn", 2023, "Báo cáo thường niên Bảo Long năm 2023", date(2024, 4, 19), "https://bctn2023.baolonginsurance.com.vn/"),
            ("bctn", 2022, "Báo cáo thường niên Bảo Long năm 2022", date(2023, 4, 20), "https://bctn2022.baolonginsurance.com.vn/"),
            ("bctn", 2021, "Báo cáo thường niên Bảo Long năm 2021", date(2022, 5, 21), ""),
            ("bctn", 2020, "Báo cáo thường niên Bảo Long năm 2020", date(2021, 5, 18), ""),
            ("bctn", 2019, "Báo cáo thường niên Bảo Long năm 2019", date(2020, 5, 20), ""),
            ("bctn", 2018, "Báo cáo thường niên Bảo Long năm 2018", date(2019, 5, 16), ""),
            ("bctn", 2017, "Báo cáo thường niên Bảo Long năm 2017", date(2018, 5, 15), ""),
            # #section-3: Thông tin Cổ đông (2026 -> 2020 — official Bảo Long docs, zero placeholder sample links)
            ("co-dong", 2026, "Nghị quyết Đại hội đồng cổ đông thường niên 2026", date(2026, 4, 20), ""),
            ("co-dong", 2025, "Nghị quyết Đại hội đồng cổ đông thường niên 2025", date(2025, 4, 22), ""),
            ("co-dong", 2024, "Nghị quyết Đại hội đồng cổ đông thường niên 2024", date(2024, 4, 24), ""),
            ("co-dong", 2023, "Nghị quyết Đại hội đồng cổ đông thường niên 2023", date(2023, 4, 25), ""),
            ("co-dong", 2022, "Thông báo mời họp Đại hội cổ đông bất thường năm 2022", date(2022, 11, 10), ""),
            ("co-dong", 2021, "Thông báo mời họp Đại hội cổ đông bất thường năm 2021", date(2021, 11, 25), ""),
            ("co-dong", 2020, "Thông báo mời họp Đại hội cổ đông bất thường năm 2020", date(2020, 5, 8), ""),
            # #section-4: Báo cáo quản trị rủi ro (2026 -> 2023)
            ("qtrr", 2026, "Báo cáo quản trị rủi ro năm 2026 (công bố định kỳ)", date(2026, 4, 1), ""),
            ("qtrr", 2025, "Báo cáo quản trị rủi ro năm 2025", date(2026, 3, 30), ""),
            ("qtrr", 2024, "Báo cáo quản trị rủi ro năm 2024", date(2025, 4, 1), ""),
            ("qtrr", 2023, "Báo cáo quản trị rủi ro năm 2023", date(2024, 4, 1), ""),
            # #section-5: Điều lệ
            ("dieu-le", 2026, "Điều lệ Tổng Công ty CP Bảo hiểm Bảo Long (sửa đổi lần thứ 14)", date(2026, 10, 29), ""),
        ]
        # Remove obsolete duplicate title year if previously seeded with year 2025 for Dieu le
        InvestorDocument.objects.filter(
            title="Điều lệ Tổng Công ty CP Bảo hiểm Bảo Long (sửa đổi lần thứ 14)",
            year=2025,
        ).delete()
        for cat, yr, title, pdate, ext_url in ir_docs:
            InvestorDocument.objects.update_or_create(
                title=title,
                defaults={
                    "category": cat,
                    "year": yr,
                    "published_date": pdate,
                    "external_url": ext_url,
                    "summary": f"Tài liệu công bố thông tin năm {yr}.",
                },
            )

    def _seed_cms(self):
        milestones = [
            (2025, "Kỷ niệm 30 năm thành lập (1995–2025)", "Khẳng định vị thế doanh nghiệp bảo hiểm phi nhân thọ cổ phần đầu tiên tại Việt Nam."),
            (2022, "Đẩy mạnh chuyển đổi số", "Ra mắt cổng tra cứu GCNBH điện tử và kênh bán Bảo Tâm An trực tuyến."),
            (1995, "Thành lập Công ty CP Bảo hiểm Bảo Long", "Chính thức đi vào hoạt động ngày 11/07/1995 tại TP. Hồ Chí Minh."),
        ]
        for idx, (yr, title, desc) in enumerate(milestones, start=1):
            CompanyMilestone.objects.get_or_create(year=yr, defaults={"title": title, "description": desc, "order": idx})

        leaders = [
            ("hdqt", "Nguyễn Văn Minh", "Chủ tịch Hội đồng Quản trị", "Thạc sĩ Tài chính — Ngân hàng", "Hơn 25 năm kinh nghiệm quản trị bảo hiểm và tài chính."),
            ("bks", "Trần Thị Lan", "Trưởng Ban Kiểm soát", "Cử nhân Kế toán — Kiểm toán", "Hơn 18 năm kinh nghiệm kiểm soát tuân thủ và kiểm toán nội bộ."),
            ("btgd", "Lê Hoàng Nam", "Tổng Giám đốc", "Thạc sĩ Quản trị Kinh doanh", "Hơn 20 năm điều hành hoạt động khai thác và tái bảo hiểm."),
        ]
        for idx, (grp, name, pos, qual, exp) in enumerate(leaders, start=1):
            LeadershipMember.objects.get_or_create(
                full_name=name,
                defaults={"group": grp, "position": pos, "qualification": qual, "experience": exp, "order": idx},
            )

        PolicyDocument.objects.get_or_create(
            title="Chính sách bảo vệ và xử lý dữ liệu cá nhân",
            defaults={
                "summary": "Tuân thủ quy định pháp luật về bảo vệ dữ liệu cá nhân của khách hàng, đối tác và người lao động.",
                "content": "Bảo Long cam kết thu thập, lưu trữ và xử lý dữ liệu cá nhân minh bạch, đúng mục đích phục vụ hợp đồng bảo hiểm và nghĩa vụ pháp lý.",
                "order": 1,
            },
        )

        news_cats = [
            ("tin-noi-bat", "Tin nổi bật", 1),
            ("tin-hoat-dong", "Tin hoạt động", 2),
            ("tin-cong-ty", "Tin công ty", 3),
            ("tin-tuc-co-dong", "Tin tức cổ đông", 4),
        ]
        cat_map = {}
        for slug, name, order in news_cats:
            cat_map[slug], _ = NewsCategory.objects.get_or_create(slug=slug, defaults={"name": name, "order": order})

        articles = [
            ("tin-noi-bat", "bao-long-day-manh-chuyen-doi-so-2026", "Bảo Long đẩy mạnh chuyển đổi số dịch vụ tra cứu & bồi thường 2026", date(2026, 8, 26), True, ""),
            ("tin-noi-bat", "bao-hiem-xe-may-2026-mua-online", "Bảo hiểm Xe máy Bảo Long 2026 — Đăng ký nhanh trên các kênh trực tuyến", date(2026, 7, 14), True, "https://www.momo.vn/bao-hiem-xe-may"),
            ("tin-hoat-dong", "hoi-nghi-so-ket-6-thang-2026", "Hội nghị Sơ kết hoạt động kinh doanh 6 tháng đầu năm 2026", date(2026, 6, 26), False, ""),
            ("tin-cong-ty", "khai-truong-van-phong-giao-dich-moi", "Mở rộng điểm giao dịch phục vụ khách hàng tại các tỉnh trọng điểm", date(2026, 5, 18), False, ""),
            ("tin-tuc-co-dong", "thong-bao-chi-tra-co-tuc-2025", "Thông báo chốt danh sách cổ đông và kế hoạch chi trả cổ tức", date(2026, 4, 29), False, ""),
            ("tin-hoat-dong", "chuong-trinh-an-sinh-xa-hoi-2026", "Bảo Long đồng hành cùng các hoạt động an sinh xã hội đầu năm 2026", date(2026, 1, 27), False, ""),
            ("tin-cong-ty", "tap-huan-nghiep-vu-dai-ly-2026", "Khóa đào tạo nghiệp vụ bảo hiểm phi nhân thọ cho đại lý mới", date(2026, 1, 10), False, ""),
        ]
        for cslug, slug, title, pdate, feat, cta in articles:
            Article.objects.get_or_create(
                slug=slug,
                defaults={
                    "category": cat_map[cslug],
                    "title": title,
                    "summary": f"Thông tin cập nhật chính thức từ Tổng Công ty Cổ phần Bảo hiểm Bảo Long — {title}.",
                    "content": f"{title}\n\nBảo hiểm Bảo Long không ngừng nâng cao chất lượng dịch vụ, minh bạch quy trình giải quyết quyền lợi và mở rộng các kênh phục vụ khách hàng trên toàn quốc.",
                    "external_cta_url": cta,
                    "published_at": pdate,
                    "is_featured": feat,
                },
            )

        ContactDocument.objects.get_or_create(
            title="QUY TRÌNH TIẾP NHẬN YÊU CẦU KHÁCH HÀNG",
            defaults={"description": "Hướng dẫn các bước tiếp nhận và phản hồi yêu cầu hỗ trợ, khiếu nại.", "order": 1},
        )
        ContactDocument.objects.get_or_create(
            title="QUY TRÌNH ƯU TIÊN ĐỐI VỚI KHÁCH HÀNG DỄ BỊ TỔN THƯƠNG",
            defaults={"description": "Chính sách hỗ trợ ưu tiên đối với người cao tuổi, người khuyết tật và trường hợp khẩn cấp.", "order": 2},
        )

