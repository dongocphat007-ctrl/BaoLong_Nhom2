# WF-08: Tài Khoản Khách Hàng Bảo Tâm An & Bảo Mật Phiên Đăng Nhập

- **App:** `orders` & `baolong_project` | **Trạng thái:** Đã triển khai
- **URL chính:** `/bao-tam-an/dang-nhap/` (`orders:login`), `POST /bao-tam-an/dang-xuat/` (`orders:logout`), `/bao-tam-an/` (`orders:portal_home`)
- **Thành phần nguồn:** `orders/views.py` (`customer_login`, `customer_logout`, `portal_home`), `baolong_project/settings.py` (`SESSION_EXPIRE_AT_BROWSER_CLOSE = True`), `templates/orders/login.html`, `templates/orders/portal_home.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    L1["Người dùng mở /bao-tam-an/dang-nhap/"] --> AUTH["AuthenticationForm (tự dịch Username/Password qua localize_form)"]
    AUTH --> POST["POST thông tin đăng nhập"]
    POST --> CHK{"form.is_valid()?"}
    CHK -- "Sai tài khoản/mật khẩu" --> F["Báo lỗi rõ ràng trên trang login.html"]
    CHK -- "Đúng" --> LOG["login(request, user) & tạo session có thời hạn theo phiên trình duyệt"]
    LOG --> PORTAL["Redirect sang /bao-tam-an/ hiển thị bảng Đơn hàng Bảo Tâm An của bạn"]
    PORTAL --> OUT{"Người dùng xử lý kết thúc phiên"}
    OUT -- "Bấm Đăng xuất" --> LO["POST /bao-tam-an/dang-xuat/ (@require_POST) -> logout()"]
    OUT -- "Đóng trình duyệt" --> EXP["SESSION_EXPIRE_AT_BROWSER_CLOSE=True -> tự hết hạn phiên"]
```

## 2. Quy Tắc Bảo Mật Phiên
- **Không giữ đăng nhập vĩnh viễn:** Thiết lập `SESSION_EXPIRE_AT_BROWSER_CLOSE = True` trong `settings.py` áp dụng cho cả tài khoản Khách hàng lẫn Django Admin, tránh tự duy trì đăng nhập khi đóng mở lại trình duyệt.
- **Chống CSRF khi đăng xuất:** `customer_logout` bắt buộc phương thức `POST` (`@require_POST`).
- **Tài khoản mẫu dev:** `khachhang1` / `BaoLong@2026` (seed bởi `seed_baolong`), `admin` / `Admin@BaoLong2026`.
