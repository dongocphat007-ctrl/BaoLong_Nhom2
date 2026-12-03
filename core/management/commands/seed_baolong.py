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
from core.models import Award, BannerSlide, QuickLink, SiteSetting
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
        if not SiteSetting.objects.exists():
            SiteSetting.objects.create()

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
            ("suc-khoe-du-lich", "Bảo hiểm Sức khỏe, Du lịch", "Hướng dẫn hồ sơ khám chữa bệnh, bảo lãnh viện phí và tai nạn du lịch.", [("BM 01/QT-CN-01", "Giấy yêu cầu trả tiền bảo hiểm sức khỏe"), ("BM 02/QT-CN-01", "Bảng kê chi tiết chi phí y tế")]),
            ("xe-co-gioi", "Bảo hiểm Xe cơ giới", "Hướng dẫn xử lý tai nạn giao thông, giám định tổn thất và sửa chữa xe.", [("BM04", "Thông báo tai nạn và yêu cầu bồi thường xe cơ giới")]),
            ("hang-hoa", "Bảo hiểm Hàng hóa", "Hướng dẫn lập biên bản giám định tổn thất hàng hóa xuất nhập khẩu.", [("BM-HH-01", "Thông báo tổn thất và yêu cầu giám định hàng hóa")]),
            ("tau-thuyen", "Bảo hiểm Tàu thuyền", "Quy trình thông báo sự cố hàng hải và hồ sơ khiếu nại thân tàu.", [("BM-TT-01", "Báo cáo tai nạn tàu thuyền")]),
            ("tai-san-ky-thuat", "Bảo hiểm Tài sản Kỹ thuật", "Quy trình giám định hiện trường cháy nổ và tổn thất công trình.", [("BM-TS-01", "Thư khiếu nại bồi thường tài sản kỹ thuật")]),
        ]
        for idx, (slug, title, summary, forms) in enumerate(guides, start=1):
            guide, _ = ClaimGuide.objects.get_or_create(
                slug=slug,
                defaults={
                    "title": title,
                    "summary": summary,
                    "steps_content": "1. Thông báo tổn thất ngay qua Hotline 1900 545517.\n2. Chuẩn bị và nộp đầy đủ hồ sơ chứng từ.\n3. Thẩm định hồ sơ.\n4. Thông báo kết quả và chi trả bồi thường.",
                    "documents_required": "- Giấy yêu cầu bồi thường\n- Bản sao Giấy chứng nhận bảo hiểm\n- Hóa đơn tài chính / Biên bản giám định liên quan.",
                    "order": idx,
                },
            )
            for f_idx, (fcode, ftitle) in enumerate(forms, start=1):
                ClaimFormFile.objects.get_or_create(
                    guide=guide, form_code=fcode, defaults={"title": ftitle, "order": f_idx}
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
        provinces_data = [
            ("TP. Hồ Chí Minh", 1, ["Phường Tân Định", "Phường Bến Thành"], True),
            ("Thành phố Hà Nội", 2, ["Phường Cửa Nam", "Phường Hoàn Kiếm"], False),
            ("Thành phố Đà Nẵng", 3, ["Phường Hải Châu"], False),
            ("Thành phố Cần Thơ", 4, ["Phường Ninh Kiều"], False),
        ]
        prov_map = {}
        for pname, order, wards, _ in provinces_data:
            prov, _ = Province.objects.get_or_create(name=pname, defaults={"order": order})
            prov_map[pname] = prov
            for wname in wards:
                Ward.objects.get_or_create(province=prov, name=wname)

        branches_data = [
            ("Trụ sở chính Bảo Long", "TP. Hồ Chí Minh", "Phường Tân Định", "185 Điện Biên Phủ, Phường Tân Định, TP. Hồ Chí Minh", "+84 028 3823 9219", True, 10.788912, 106.696281),
            ("Bảo Long TP. Hồ Chí Minh", "TP. Hồ Chí Minh", "Phường Bến Thành", "50Bis-52 Phạm Hồng Thái, Phường Bến Thành, TP.HCM", "(028) 3824 5555", False, 10.771234, 106.694512),
            ("Bảo Long Hà Nội", "Thành phố Hà Nội", "Phường Cửa Nam", "Số 49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội", "(024) 3943 8888", False, 21.022145, 105.853120),
            ("Bảo Long Đà Nẵng", "Thành phố Đà Nẵng", "Phường Hải Châu", "Đường Nguyễn Văn Linh, Hải Châu, Đà Nẵng", "(0236) 3888 999", False, 16.060100, 108.216200),
            ("Bảo Long Cần Thơ", "Thành phố Cần Thơ", "Phường Ninh Kiều", "Đại lộ Hòa Bình, Ninh Kiều, Cần Thơ", "(0292) 3812 777", False, 10.034185, 105.787582),
        ]
        for bname, pname, wname, addr, phone, is_hq, lat, lng in branches_data:
            prov = prov_map[pname]
            ward = Ward.objects.filter(province=prov, name=wname).first()
            Branch.objects.get_or_create(
                name=bname,
                defaults={
                    "province": prov,
                    "ward": ward,
                    "address": addr,
                    "phone": phone,
                    "is_headquarters": is_hq,
                    "latitude": lat,
                    "longitude": lng,
                },
            )

        jobs = [
            ("Chuyên viên Quản lý Nghiệp vụ Tài sản Kỹ thuật", "TP. Hồ Chí Minh", date(2026, 12, 31)),
            ("Chuyên viên Tái bảo hiểm", "TP. Hồ Chí Minh", date(2026, 12, 31)),
            ("Chuyên viên Bồi thường Xe cơ giới", "Thành phố Hà Nội", date(2026, 12, 31)),
            ("Chuyên viên Khai thác Bảo hiểm Doanh nghiệp", "Thành phố Đà Nẵng", date(2026, 12, 31)),
        ]
        for title, loc, dl in jobs:
            JobPosting.objects.get_or_create(
                title=title,
                defaults={
                    "location": loc,
                    "deadline": dl,
                    "year": 2026,
                    "requirements": "Tốt nghiệp Đại học chuyên ngành Bảo hiểm, Tài chính, Kinh tế hoặc Kỹ thuật; kỹ năng giao tiếp tốt.",
                    "description": "Thẩm định, khai thác hợp đồng và phối hợp giải quyết quyền lợi khách hàng theo phân công.",
                },
            )

        ir_docs = [
            ("bctc", 2026, "Báo cáo tài chính Quý I/2026", date(2026, 4, 28)),
            ("bctc", 2025, "Báo cáo tài chính kiểm toán năm 2025", date(2026, 3, 25)),
            ("bctn", 2025, "Báo cáo thường niên Bảo Long năm 2025", date(2026, 4, 15)),
            ("co-dong", 2026, "Nghị quyết Đại hội đồng cổ đông thường niên 2026", date(2026, 4, 20)),
            ("qtrr", 2025, "Báo cáo quản trị rủi ro năm 2025", date(2026, 3, 30)),
            ("dieu-le", 2025, "Điều lệ Tổng Công ty CP Bảo hiểm Bảo Long (sửa đổi lần thứ 14)", date(2025, 5, 10)),
        ]
        for cat, yr, title, pdate in ir_docs:
            InvestorDocument.objects.get_or_create(
                title=title,
                defaults={"category": cat, "year": yr, "published_date": pdate, "summary": f"Tài liệu công bố thông tin năm {yr}."},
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

