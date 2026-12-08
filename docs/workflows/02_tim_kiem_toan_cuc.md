# WF-02: Tìm Kiếm Toàn Cục Đa Phân Hệ

- **App:** `core` | **Trạng thái:** Đã triển khai
- **URL:** `/tim-kiem/?q=...` (`core:search`)
- **Thành phần nguồn:** `core/views.py` (`global_search`), `core/validators.py` (`paginate_queryset`), `core/i18n.py` (`translate_text`, `pick`), `templates/core/search_results.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    S["Người dùng nhập từ khóa ở ô Search (Header hoặc trang /tim-kiem/)"] --> GET["GET /tim-kiem/?q=..."]
    GET --> STRIP["Cắt khoảng trắng query = q.strip() & đo thời gian"]
    STRIP --> CHK{"query có rỗng không?"}
    CHK -- "Rỗng" --> EMPTY["Trả danh sách rỗng & gợi ý nhập từ khóa"]
    CHK -- "Có từ khóa" --> Q1["Tìm Product (name, summary, is_active=True)"]
    CHK -- "Có từ khóa" --> Q2["Tìm Article (title, summary, is_published=True)"]
    CHK -- "Có từ khóa" --> Q3["Tìm Branch (name, address)"]
    CHK -- "Có từ khóa" --> Q4["Tìm JobPosting (title, location, is_active=True)"]
    Q1 & Q2 & Q3 & Q4 --> LOC["Dịch kết quả qua translate_text & pick theo current_lang"]
    LOC --> PAG["Phân trang 10 kết quả/trang (paginate_queryset)"]
    PAG --> RES["Render search_results.html (tự escape HTML/XSS, đếm tổng & elapsed)"]
```

## 2. Quy Tắc An Toàn & Nghiệp Vụ
- **Chống XSS / SQLi:** Truy vấn dùng Django ORM `icontains` (parameterized query) và Django template auto-escape nên chuỗi `<script>...</script>` hay `' OR 1=1 --` không thực thi và không gây lỗi 500.
- **Song ngữ:** Tiêu đề nhóm (`Sản phẩm / Products`, `Tin tức / News`, `Mạng lưới / Network`, `Tuyển dụng / Careers`), tên mục và đoạn mô tả đều đi qua `translate_text(..., lang)` trước khi hiển thị.
