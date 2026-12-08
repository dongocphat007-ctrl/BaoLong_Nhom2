# WF-07: Đăng Ký Hợp Đồng & Tính Phí Trực Tuyến Bảo Tâm An

- **App:** `orders` (liên kết `lookup`) | **Trạng thái:** Đã triển khai
- **URL chính:** `/bao-tam-an/` (`orders:portal_home`), `/bao-tam-an/dang-ky/` (`orders:register`), `/bao-tam-an/don-hang/<order_code>/` (`orders:order_detail`), `POST /bao-tam-an/don-hang/<order_code>/thanh-toan/` (`orders:confirm_payment`)
- **Thành phần nguồn:** `orders/models.py` (`InsurancePlan`, `InsuranceOrder`), `orders/forms.py` (`BaoTamAnOrderForm`), `orders/views.py`, `lookup/models.py` (`PolicyCertificate`, `PaymentRecord`), `templates/orders/portal_home.html`, `templates/orders/register.html`, `templates/orders/order_detail.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    P["Người dùng mở /bao-tam-an/ -> bấm Đăng ký mua ngay (/bao-tam-an/dang-ky/)"] --> INIT["Hiển thị các InsurancePlan & nhúng bảng giá JSON (#bta-pricing-data)"]
    INIT --> CALC["JS tự động tính phí tức thì theo Gói (plan) & Chu kỳ (Tháng/Năm) lên ô chỉ đọc bta_fee_preview"]
    CALC --> SUB["Người dùng điền thông tin Người mua, NĐBH & tick agreed_terms -> POST"]
    SUB --> VAL{"BaoTamAnOrderForm.is_valid()?"}
    VAL -- "Sai SĐT / CMND 9-12 số / Ngày sinh / chưa tick điều khoản" --> ERR["Hiển thị lỗi chi tiết tại từng trường"]
    VAL -- "Hợp lệ" --> SRV["InsuranceOrder.save(): tự tính lại calculated_fee từ InsurancePlan.fee_for_cycle(), sinh mã BTA-YYYYMMDD-XXXX (pending)"]
    SRV --> DET["Redirect sang /bao-tam-an/don-hang/<order_code>/"]
    DET --> PAY["Người dùng bấm Xác nhận Thanh toán (POST /thanh-toan/)"]
    PAY --> SYNC["Cập nhật payment_status='paid' -> tự tạo PolicyCertificate & PaymentRecord trong lookup"]
    SYNC --> DONE["Thông báo thành công + link tra cứu GCNBH & lịch sử thanh toán"]
```

## 2. Quy Tắc An Toàn Tài Chính & Kiểm Định
- **Chống sửa giá từ phía client:** Ô phí trên trình duyệt chỉ là xem trước (`readonly disabled`). Khi lưu đơn hàng, server luôn tính lại `calculated_fee` từ `plan.fee_for_cycle(billing_cycle)`.
- **Kiểm tra đầu vào chặt:** `buyer_phone` qua `validate_vietnam_phone`, `insured_dob` chấp nhận `DD/MM/YYYY` hoặc `YYYY-MM-DD`, `insured_id_number` bắt buộc `9–12` chữ số, và `agreed_terms` bắt buộc `True`.
- **Liên thông Cổng tra cứu:** Thanh toán xong tự động ghi nhận vào `PolicyCertificate` (`cert_type='person'`, `cert_number=order.order_code`, `status='Đang hiệu lực'`) và `PaymentRecord` (`contract_number=order.order_code`, `lookup_code=order.insured_id_number`, `status='Đã thanh toán'`).
