# BaoLong_Nhom2

Dự án Nhóm 2 (**5 thành viên**) — **Kiểm thử toàn diện & Xây dựng hệ thống Web Django (`baolong_project`)** mô phỏng, chuẩn hóa và khắc phục lỗi từ website chính thức [https://baolonginsurance.com.vn/](https://baolonginsurance.com.vn/) cùng 3 cổng nghiệp vụ (`tracuu`, `thanhtoan`, `bta`), gồm **11 Phần → 18 Chức năng lớn → 68 Chức năng nhỏ** trên **9 Django Apps** (`core`, `products`, `orders`, `claims`, `lookup`, `network`, `recruitment`, `investors`, `cms`), hỗ trợ song ngữ **VN ↔ EN** và điều phối giao diện theo mùa.

---

## 1. Phân Công 5 Thành Viên (Kiểm Thử + Phát Triển Django Apps)

| Thành viên | Vai trò & Apps Django | Phạm vi kiểm thử (`Phần \| CN lớn \| CN nhỏ`) | Kế hoạch cá nhân |
| :--- | :--- | :--- | :--- |
| **Đỗ Ngọc Phát (`TV1`)** | **Trưởng nhóm / Test Lead & Core Architect** (`core`) | *2 Phần \| 4 CN lớn \| 16 CN nhỏ* (Header/11 Menu/Footer/Sitemap, Tìm kiếm, Đa ngôn ngữ, Trang chủ & Hiệu ứng Mùa) | [TV1_DoNgocPhat.md](./docs/plans/TV1_DoNgocPhat.md) |
| **Lâm Chí Vĩ (`TV2`)** | **Product & E-commerce** (`products`, `orders`) | *2 Phần \| 4 CN lớn \| 15 CN nhỏ* (SP Cá nhân, Doanh nghiệp, Môi trường mạng, Công bố mới & Cổng Bảo Tâm An) | [TV2_LamChiVi.md](./docs/plans/TV2_LamChiVi.md) |
| **Nguyễn Phan Minh Hiếu (`TV3`)** | **Claims & Lookup** (`claims`, `lookup`) | *2 Phần \| 2 CN lớn \| 8 CN nhỏ* (Bồi thường 5 nhóm, Biểu mẫu PDF/DOCX, Form yêu cầu BT & Cổng Tra cứu GCNBH / Thanh toán / Tiến độ BT) | [TV3_NguyenPhanMinhHieu.md](./docs/plans/TV3_NguyenPhanMinhHieu.md) |
| **Huỳnh Thị Kim Trang (`TV4`)** | **Network, HR & Investors** (`network`, `recruitment`, `investors`) | *3 Phần \| 4 CN lớn \| 15 CN nhỏ* (Mạng lưới 25 Tỉnh/Xã & Maps, Tuyển dụng 5 vị trí & Upload CV `< 1MB`, Đại lý 34 Tỉnh/Xã & Nhà đầu tư 5 mục) | [TV4_HuynhThiKimTrang.md](./docs/plans/TV4_HuynhThiKimTrang.md) |
| **Nguyễn Thị Yến Nhi (`TV5`)** | **CMS & Responsive UI** (`cms`, `static/`) | *2 Phần \| 4 CN lớn \| 14 CN nhỏ* (Giới thiệu, Chính sách, Tin tức, Liên hệ & Responsive Mobile/Tablet/Console/Slow 3G) | [TV5_NguyenThiYenNhi.md](./docs/plans/TV5_NguyenThiYenNhi.md) |

---

## 2. Tài Liệu Kiểm Thử, Workflow Chức Năng & Quản Lý Dự Án

- [Danh mục 17 Workflow Chức năng Hệ thống (`docs/workflows/README.md`)](./docs/workflows/README.md) — Sơ đồ luồng xử lý (Mermaid), đường dẫn, validation và chi tiết kỹ thuật từng phân hệ.
- [Thống kê & Bóc tách 11 Phần / 18 Chức năng lớn / 68 Chức năng nhỏ (`docs/DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md`)](./docs/DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · [CSV (`docs/CHUC_NANG_WEBSITE_A_Z.csv`)](./docs/CHUC_NANG_WEBSITE_A_Z.csv)
- [Kế hoạch kiểm thử tổng thể (`docs/TEST_PLAN.md`)](./docs/TEST_PLAN.md)
- [Bộ 60 Test Case chi tiết (`docs/TEST_CASES.md`)](./docs/TEST_CASES.md) · [CSV (`docs/TEST_CASES.csv`)](./docs/TEST_CASES.csv)
- [Kiến trúc Django & Phân công code (`docs/DEV_TASK_SPLIT.md`)](./docs/DEV_TASK_SPLIT.md)
- [Google Sheet theo dõi trực tuyến 5 Tab — Cây chức năng, Tick kiểm thử & 60 Test Cases](https://docs.google.com/spreadsheets/d/12XhMGniwjyhmzuFtRezmts1QRfxpLxM6bfv6nrQq5DY/edit)
- [Quy trình làm việc với Git (`GIT_WORKFLOW.md`)](./GIT_WORKFLOW.md)

---

## 3. Các Lỗi Đã Đối Chiếu & Khắc Phục Từ Báo Cáo Kiểm Thử Thành Viên

- **Phân hệ Bồi thường (`TV3`: `CN-33`, `CN-34`, `CN-35` — `BUG-01..05`, `IMP-01..02`):**
  - Loại bỏ lỗi lặp tiêu đề (`BUG-01`) và chồng chéo 3 tiêu đề khu vực Form (`BUG-02`); hiển thị tường minh ngày hiệu lực **`Áp dụng từ ngày 01/07/2026`** trên từng nhóm bồi thường (`CN-33`).
  - Chuẩn hóa slug sạch `/boi-thuong/xe-co-gioi/` (không dư hậu tố `-1`, có redirect `301` từ đường dẫn cũ), bổ sung đủ bộ tải PDF Quy trình / HSBT và biểu mẫu `.docx` (`BM 01, 02, 03, 19/QT-CN-01`, `BM 04/QT-GĐBT-08`, ...) trả `HTTP 200` không lỗi mã hóa URL (`CN-33`, `CN-34`).
  - Ẩn hoàn toàn chuỗi validation messages khỏi DOM tĩnh (`BUG-05`), chỉ render động qua JS khi người dùng gửi thiếu/sai hoặc qua Django `.errorlist` theo từng trường.
  - Hỗ trợ đính kèm chứng từ ảnh/PDF (`IMP-01`: `.jpg/.jpeg/.png/.pdf/.doc/.docx`, tối đa `5MB`), nâng cấp chống spam bằng **Smart Verify** thân thiện mobile kèm nút **Làm mới mã** AJAX không làm mất dữ liệu đang nhập + Honeypot (`IMP-02`), sẵn sàng bật **Cloudflare Turnstile / Google reCAPTCHA v3** qua biến môi trường.
  - Gửi email xác nhận an toàn qua `EMAIL_BACKEND` (`console` mặc định khi dev, tránh lỗi SMTP 500) và chuẩn hóa khớp số điện thoại khi tra cứu tiến độ tại `/tra-cuu/boi-thuong/`.
- **Footer & Thông tin liên hệ (`CN-07`, `CN-33..35`, `CN-63` — `BUG-03`, `BUG-04`):**
  - Loại bỏ ký tự `/` thừa ở chân trang (`BUG-03`), cập nhật dòng bản quyền động theo năm hiện tại `Copyright © {% now "Y" %} Bao Long Insurance` (`BUG-04`), thống nhất địa chỉ `TP. Hồ Chí Minh`, chuẩn hóa SĐT quốc tế `+84 28 3823 9219` (bỏ số `0` sau `+84`) kèm liên kết `tel:` và `mailto:`; sửa tag bị xuống dòng ở thanh Gold Bar Footer.
- **Mạng lưới, Tuyển dụng, Đại lý & Nhà đầu tư (`TV4`: `CN-40..54`):**
  - Tách 25 Tỉnh/Thành có chi nhánh cho Mạng lưới vs 34 Tỉnh/Thành cho Đại lý; bổ sung 5 vị trí tuyển dụng 2026 + upload CV `< 1MB` 2 lớp; loại bỏ link mẫu giả trên Nhà đầu tư, thêm bộ lọc Năm AJAX theo từng mục, tải PDF chuẩn `HTTP 200` và sửa neo Footer `#section-4`/`#section-5`.

---

## 4. Hướng Dẫn Cài Đặt & Chạy Hệ Thống Cục Bộ

1. **Tạo môi trường ảo & cài thư viện:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
2. **Khởi tạo cơ sở dữ liệu & nạp dữ liệu mẫu toàn bộ 9 apps:**
   ```powershell
   python manage.py migrate
   python manage.py seed_baolong
   ```
   - **Admin dev mặc định:** `admin` / `Admin@BaoLong2026`
   - **Khách hàng Bảo Tâm An mẫu:** `khachhang1` / `BaoLong@2026`
3. **Kiểm tra cấu hình & chạy toàn bộ bộ test tự động:**
   ```powershell
   python manage.py check
   python manage.py test
   ```
4. **Chạy server phát triển:**
   ```powershell
   python manage.py runserver
   ```
   - Website chính: `http://127.0.0.1:8000/`
   - Django Admin: `http://127.0.0.1:8000/admin/`
5. **Biến môi trường tùy chọn (Production):**
   - `DJANGO_EMAIL_BACKEND`, `DJANGO_DEFAULT_FROM_EMAIL`, `CLAIMS_NOTIFICATION_EMAIL` (cấu hình gửi mail SMTP thực tế).
   - `TURNSTILE_SITE_KEY` & `TURNSTILE_SECRET_KEY` (hoặc `RECAPTCHA_V3_SITE_KEY` & `RECAPTCHA_V3_SECRET_KEY`) để bật Cloudflare Turnstile / Google reCAPTCHA v3 trên Form Yêu cầu giải quyết bồi thường.
