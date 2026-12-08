# WF-13: Kênh Đại Lý Bảo Hiểm & Form Đăng Ký 34 Tỉnh/Thành

- **App:** `recruitment` (dùng chung `network` Wards API) | **Trạng thái:** Đã triển khai
- **URL chính:** `/dai-ly/` (`recruitment:agent_page`), `/tuyen-dung-dai-ly/dai-ly/` (`recruitment:agent_page_alias`), `/tuyen-dung/api/wards/?province=<id>` (`recruitment:wards_api`)
- **Thành phần nguồn:** `recruitment/models.py` (`AgentRegistration`), `recruitment/forms.py` (`AgentRegistrationForm`), `recruitment/views.py` (`agent_page`), `templates/recruitment/agent_page.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    AG["Người dùng mở /dai-ly/ hoặc /tuyen-dung-dai-ly/dai-ly/"] --> SPY["Thanh Sticky Floating Nav 5 mục (#section-1..#section-5) theo dõi cuộn"]
    SPY --> SEC["Hiển thị Đại lý Bảo Long (#section-1), Quyền lợi (#section-2), E-learning (#section-3), 3 FAQ đóng/mở (#section-4), Form đăng ký (#section-5)"]
    SEC --> P34["Chọn Tỉnh / Thành từ danh sách 34 Tỉnh/Thành phố"]
    P34 --> AJAX["JS main.js gọi /tuyen-dung/api/wards/?province=<id> -> cập nhật dropdown Phường / Xã"]
    AJAX --> FILL["Nhập Họ tên, SĐT, Email, CMND/CCCD, Ngày cấp (input date), Nơi cấp, Radio Giới tính (Nam/Nữ/Không xác định), Mục đích"]
    FILL --> POST["Bấm Gửi đăng ký đại lý -> POST (Lưu ý: không có checkbox điều khoản theo đúng web chính)"]
    POST --> VAL{"AgentRegistrationForm.is_valid()?"}
    VAL -- "Thiếu trường / Sai SĐT / Sai Email / CMND khác 9-12 số / Phường không thuộc Tỉnh" --> ERR["Báo lỗi cụ thể từng trường bằng ngôn ngữ đang chọn"]
    VAL -- "Hợp lệ" --> OK["Lưu AgentRegistration & Redirect kèm thông báo thành công"]
```

## 2. Lưu Ý Khớp Thực Tế Website Chính
- **Số tỉnh/thành:** Form Đại lý dùng toàn bộ **34 Tỉnh/Thành phố** (khác với **25 Tỉnh/Thành phố** có chi nhánh trên trang Mạng lưới).
- **Xác minh Checkbox điều khoản (`CN-49b`):** Trên `baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly`, form Đăng ký đại lý thực tế **không** có checkbox điều khoản; phiên bản Django giữ đồng nhất theo thiết kế này và dùng CSRF bảo vệ gửi form.
