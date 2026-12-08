# Kiến Trúc Django & Phân Công Code Cho Nhóm 5 Người (`BaoLong_Nhom2`)

## 1. Cấu trúc tổng thể Project Django

Toàn bộ các phân hệ của website Bảo Long Insurance (11 mục điều hướng chính + 3 cổng nghiệp vụ `Bảo Tâm An`, `Tra cứu GCNBH`, `Tra cứu thanh toán`) được quy hoạch thành **1 Project Django thống nhất (`baolong_project`)** với **9 Django Apps**:

```text
Project_BaoLong_Nhom2/
├── manage.py
├── requirements.txt
├── .gitignore
├── baolong_project/        # Cấu hình chính: settings.py, urls.py, wsgi.py, asgi.py
├── core/                   # TV1 (Đỗ Ngọc Phát): Trang chủ, Tìm kiếm, i18n, Validators, Seed data
├── products/               # TV2 (Lâm Chí Vĩ): Sản phẩm Cá nhân, Doanh nghiệp, Môi trường mạng, Công bố mới
├── orders/                 # TV2 (Lâm Chí Vĩ): Cổng Bảo Tâm An (Gói phí, Đăng ký tính phí, Thanh toán, Auth)
├── claims/                 # TV3 (Nguyễn Phan Minh Hiếu): Bồi thường 5 nhóm, Biểu mẫu & Form yêu cầu bồi thường
├── lookup/                 # TV3 (Nguyễn Phan Minh Hiếu): Tra cứu GCNBH (Xe/Người), Tra cứu thanh toán & Tiến độ BT
├── network/                # TV4 (Huỳnh Thị Kim Trang): Mạng lưới Tỉnh/Thành -> Xã/Phường + API JSON + Maps
├── recruitment/            # TV4 (Huỳnh Thị Kim Trang): Tuyển dụng (Upload CV < 1MB) & Đăng ký Đại lý 2 cấp
├── investors/              # TV4 (Huỳnh Thị Kim Trang): Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF)
├── cms/                    # TV5 (Nguyễn Thị Yến Nhi): Giới thiệu, Chính sách, Tin tức - Sự kiện & Liên hệ
├── templates/              # base.html, includes/ (header, footer, breadcrumb, pagination, floating) & templates theo app
├── static/                 # css/style.css, js/main.js
└── docs/                   # Tài liệu TEST_PLAN.md, TEST_CASES.md, TEST_CASES.csv, DEV_TASK_SPLIT.md
```

---

## 2. Phân công phát triển chi tiết theo 5 thành viên (Ai làm Phần nào → Chức năng lớn → Chức năng nhỏ)

- **Bảng cây phân công tổng hợp (5 Thành viên → 11 Phần → 18 Chức năng lớn → 68 Chức năng nhỏ):** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](./DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) | [CHUC_NANG_WEBSITE_A_Z.csv](./CHUC_NANG_WEBSITE_A_Z.csv)
- **Google Sheet trực tuyến 5 Tab:** [Mở bảng theo dõi phân công & tiến độ](https://docs.google.com/spreadsheets/d/12XhMGniwjyhmzuFtRezmts1QRfxpLxM6bfv6nrQq5DY/edit)

| Thành viên | Vai trò & Apps phụ trách | Phần → Chức năng lớn → Chức năng nhỏ | Models chính | URLs chính | Kế hoạch chi tiết |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Đỗ Ngọc Phát (`TV1`)** | **Trưởng nhóm & Core Architect** (`core`) | **2 Phần \| 4 CN lớn \| 16 CN nhỏ:**<br>1. Khung chung (`L01` Header/11 Menu/Breadcrumb, `L02` Footer/4 Nút nổi/Sitemap)<br>2. Trang chủ & Tìm kiếm (`L03` Search, `L04` Trang chủ 5 khối) | `BannerSlide`, `Award`, `QuickLink`, `SiteSetting` | `/`, `/tim-kiem/`, `/ngon-ngu/`, `/sitemap/` | [TV1_DoNgocPhat.md](./plans/TV1_DoNgocPhat.md) |
| **Lâm Chí Vĩ (`TV2`)** | Product & E-commerce (`products`, `orders`) | **2 Phần \| 4 CN lớn \| 15 CN nhỏ:**<br>3. Hệ thống Sản phẩm (`L05` SP Cá nhân, `L06` SP Doanh nghiệp, `L07` Môi trường mạng & Công bố mới)<br>4. Cổng Bảo Tâm An (`L08` Gói BH, Mua 3 bước, Tính phí, Hợp đồng & BT) | `ProductCategory`, `Product`, `ProductBenefitTab`, `ProductFAQ`, `InsurancePlan`, `InsuranceOrder` | `/san-pham/...`, `/bao-tam-an/...` | [TV2_LamChiVi.md](./plans/TV2_LamChiVi.md) |
| **Nguyễn Phan Minh Hiếu (`TV3`)** | Claims & Lookup (`claims`, `lookup`) | **2 Phần \| 2 CN lớn \| 8 CN nhỏ:**<br>5. Nghiệp vụ Bồi thường (`L09` 5 nhóm BT, PDF/DOCX, Form yêu cầu BT)<br>6. Cổng Tra cứu (`L10` GCNBH Xe/Người, Thanh toán & Tiến độ BT) | `ClaimGuide`, `ClaimFormFile`, `ClaimRequest`, `PolicyCertificate`, `PaymentRecord` | `/boi-thuong/...`, `/tra-cuu/thong-tin/`, `/tra-cuu/thanh-toan/`, `/tra-cuu/boi-thuong/` | [TV3_NguyenPhanMinhHieu.md](./plans/TV3_NguyenPhanMinhHieu.md) |
| **Huỳnh Thị Kim Trang (`TV4`)** | Network, HR & Investors (`network`, `recruitment`, `investors`) | **3 Phần \| 4 CN lớn \| 15 CN nhỏ:**<br>7. Mạng lưới (`L11` Lọc 25 Tỉnh/Xã, Maps, 46+ ĐV)<br>8. Tuyển dụng & Đại lý (`L12` CV `<1MB`, `L13` ĐK Đại lý 34 Tỉnh/Xã)<br>9. Nhà đầu tư (`L14` 5 mục, Lọc Năm, PDF) | `Province`, `Ward`, `Branch`, `JobPosting`, `JobApplication`, `AgentRegistration`, `InvestorDocument` | `/mang-luoi/`, `/tuyen-dung/`, `/dai-ly/`, `/nha-dau-tu/` | [TV4_HuynhThiKimTrang.md](./plans/TV4_HuynhThiKimTrang.md) |
| **Nguyễn Thị Yến Nhi (`TV5`)** | CMS & Responsive UI (`cms`, `static/`) | **2 Phần \| 4 CN lớn \| 14 CN nhỏ:**<br>10. Giới thiệu & Chính sách (`L15` `#about-1..6`, `L16` Chính sách PDF)<br>11. Tin tức, Liên hệ & Responsive (`L17` Tin 4 mục, `L18` Liên hệ & Mobile/Tablet UI) | `CompanyMilestone`, `LeadershipMember`, `PolicyDocument`, `NewsCategory`, `Article`, `ContactDocument`, `ContactMessage` | `/gioi-thieu/`, `/chinh-sach/`, `/tin-tuc/...`, `/lien-he/` | [TV5_NguyenThiYenNhi.md](./plans/TV5_NguyenThiYenNhi.md) |

---

## 3. Hướng dẫn chạy cục bộ cho từng thành viên

1. **Cài đặt môi trường ảo & thư viện:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Tạo cơ sở dữ liệu & nạp dữ liệu mẫu toàn bộ 11 phân hệ:**
   ```powershell
   python manage.py migrate
   python manage.py seed_baolong
   ```
   - Tài khoản Admin mặc định do `seed_baolong` tạo (chỉ dùng cho dev cục bộ): username `admin`, password `Admin@BaoLong2026`.
   - Tài khoản Khách hàng mẫu trên Bảo Tâm An: username `khachhang1`, password `BaoLong@2026`.
3. **Chạy toàn bộ bộ kiểm thử tự động:**
   ```powershell
   python manage.py test
   ```
4. **Chạy server phát triển:**
   ```powershell
   python manage.py runserver
   ```
   Truy cập `http://127.0.0.1:8000/` (trang chủ) và `http://127.0.0.1:8000/admin/` (quản trị Django Admin).

---

## 4. Quy trình làm việc Git cho 5 thành viên

Thực hiện theo [GIT_WORKFLOW.md](../GIT_WORKFLOW.md):
- Mỗi người tách nhánh riêng từ `develop` theo app mình phụ trách:
  - `feature/core-home-search` (Đỗ Ngọc Phát)
  - `feature/products-orders` (Lâm Chí Vĩ)
  - `feature/claims-lookup` (Nguyễn Phan Minh Hiếu)
  - `feature/network-hr-investors` (Huỳnh Thị Kim Trang)
  - `feature/cms-responsive` (Nguyễn Thị Yến Nhi)
- Trước khi tạo Pull Request vào `develop`, bắt buộc chạy `python manage.py check` và `python manage.py test` đạt `OK`.

