# WF-14: Cổng Quan Hệ Nhà Đầu Tư (5 Chuyên Mục, Lọc Năm AJAX & Tải PDF)

- **App:** `investors` | **Trạng thái:** Đã triển khai
- **URL chính:** `/nha-dau-tu/` (`investors:list`), `GET /nha-dau-tu/api/filter/` (`investors:filter_api`), `GET /nha-dau-tu/tai-lieu/<pk>/pdf/` (`investors:download_pdf`)
- **Thành phần nguồn:** `investors/models.py` (`InvestorDocument`), `investors/views.py`, `investors/urls.py`, `templates/investors/investor_list.html`, `templates/includes/footer.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    IR["Người dùng mở /nha-dau-tu/ (hoặc bấm 5 link Nhà đầu tư từ Footer)"] --> VIEW["investor_list chuẩn bị 5 khối #section-1..#section-5 + dải năm riêng từng chuyên mục"]
    VIEW --> SEC1["#section-1 Báo cáo tài chính (2026 -> 2015)"]
    VIEW --> SEC2["#section-2 Báo cáo thường niên (2025 -> 2017, bctn2022-2025 & PDF 2017-2021)"]
    VIEW --> SEC3["#section-3 Thông tin Cổ đông (2026 -> 2020)"]
    VIEW --> SEC4["#section-4 Báo cáo quản trị rủi ro (2026 -> 2023)"]
    VIEW --> SEC5["#section-5 Điều lệ (sửa đổi lần thứ 14)"]

    VIEW --> FIL{"Cách lọc Năm?"}
    FIL -- "Bộ lọc tổng đầu trang (?year=&category=)" --> RELOAD["Lọc queryset server & render lại trang"]
    FIL -- "Dropdown Năm ngay trên từng chuyên mục" --> AJAX["JS main.js gọi GET /nha-dau-tu/api/filter/?category=...&year=..."]
    AJAX --> RENDER["Render lại thẻ tài liệu đúng mục đó không tải lại cả trang"]

    SEC1 & SEC2 & SEC3 & SEC4 & SEC5 --> DL{"Loại liên kết tài liệu?"}
    DL -- "Có external_url (bctn2022-2025)" --> EXT["Mở microsite chính thức target=_blank"]
    DL -- "Có file upload pdf_file" --> UP["Tải tệp PDF đính kèm (HTTP 200)"]
    DL -- "Không có file ngoài (tài liệu nội bộ)" --> GEN["GET /nha-dau-tu/tai-lieu/<pk>/pdf/ trả tệp PDF chuẩn %PDF-1.4 (HTTP 200)"]
```

## 2. Điểm Đã Khắc Phục Theo Báo Cáo Kiểm Thử
- **Không còn link mẫu giả:** Loại bỏ hoàn toàn mọi liên kết trỏ tới `file-examples.com` (`Thông tin cổ đông`) và `africau.edu` (`BCTC Quý I/2022`).
- **Đủ dải năm từng mục:** Đáp ứng đủ mốc năm `2026–2015` (BCTC), `2025–2017` (BCTN), `2026–2020` (Cổ đông), `2026–2023` (QTRR) và `Điều lệ lần 14`.
- **Khớp neo Footer:** Cột Nhà đầu tư dưới Footer trỏ chính xác `#section-4` (`Báo cáo quản trị rủi ro`) và `#section-5` (`Điều lệ`), không bị tráo nhầm.
