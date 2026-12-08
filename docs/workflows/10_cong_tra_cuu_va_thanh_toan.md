# WF-10: Cổng Tra Cứu Giấy Chứng Nhận, Thanh Toán & Tiến Độ Bồi Thường

- **App:** `lookup` | **Trạng thái:** Đã triển khai
- **URL chính:** `/tra-cuu/thong-tin/` (`lookup:certificate`), `/tra-cuu/thanh-toan/` (`lookup:payment`), `/tra-cuu/boi-thuong/` (`lookup:claim_status`)
- **Thành phần nguồn:** `lookup/models.py` (`PolicyCertificate`, `PaymentRecord`), `claims/models.py` (`ClaimRequest`), `lookup/views.py`, `templates/lookup/certificate_lookup.html`, `templates/lookup/payment_lookup.html`, `templates/lookup/claim_status_lookup.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    PORTAL["Người dùng chọn Cổng tra cứu"] --> TAB{"Chọn phân hệ tra cứu"}

    TAB -- "/tra-cuu/thong-tin/" --> CT{"Loại bảo hiểm?"}
    CT -- "vehicle (Xe cơ giới)" --> V1["Nhập Số GCNBH (*), Chủ xe, Biển kiểm soát, Số khung, Số máy"]
    CT -- "person (Con người)" --> P1["Nhập Số GCNBH (*), Tên NĐBH, Loại định danh, Số định danh"]
    V1 & P1 --> Q1["Kiểm tra trường (*) -> truy vấn PolicyCertificate"]

    TAB -- "/tra-cuu/thanh-toan/" --> PAY["Nhập Số hợp đồng (*) & Mã số tra cứu (*) -> truy vấn PaymentRecord"]
    TAB -- "/tra-cuu/boi-thuong/" --> CLM["Nhập Mã hồ sơ (*) & Số điện thoại (*) -> truy vấn ClaimRequest"]

    Q1 & PAY & CLM --> RES{"Tìm thấy bản ghi khớp?"}
    RES -- "Thiếu trường (*) hoặc không khớp" --> E["Hiển thị thông báo lỗi / không tìm thấy rõ ràng (không lỗi 500)"]
    RES -- "Tìm thấy" --> OK["Hiển thị kết quả chi tiết (dịch trạng thái & sản phẩm theo current_lang)"]
```

## 2. Ghi Chú An Toàn & Dữ Liệu Mẫu
- **Dữ liệu mẫu sẵn:** GCNBH Xe `BL-XC-2026-001` (`51H-12345`), GCNBH Người `BL-CN-2026-001`, Thanh toán `HD-2026-001` / `PAY-2026-001`, Hồ sơ BT `BT-20261202-0001` / `0901234567`, cộng toàn bộ đơn Bảo Tâm An đã thanh toán qua `orders:confirm_payment`.
- **Chuẩn hóa SĐT khi tra cứu bồi thường:** `claim_status_lookup` chuẩn hóa số điện thoại (`0...` / `+84...`, có hoặc không có khoảng trắng/dấu gạch) nên khách hàng tra cứu được dù nhập định dạng nội địa hay quốc tế (`+84 901 234 567`).
- **Chống XSS / SQLi:** Toàn bộ truy vấn dùng ORM `iexact` / `icontains`, không ghép chuỗi SQL thô.
