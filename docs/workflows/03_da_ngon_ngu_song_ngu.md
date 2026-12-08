# WF-03: Chuyển Đổi Đa Ngôn Ngữ Song Ngữ (`VN ↔ EN`)

- **App:** `core` | **Trạng thái:** Đã triển khai
- **URL:** `POST /ngon-ngu/` (`core:set_language`)
- **Thành phần nguồn:** `core/views.py` (`set_language`), `core/context_processors.py` (`site_context`), `core/i18n.py` (`UI_TEXT`, `VI_TO_EN_EXACT`, `translate_text`, `localize_form`, `pick`), `core/templatetags/bl_i18n.py` (builtin filter `tr`), `baolong_project/settings.py`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    BTN["Người dùng chọn VN hoặc EN ở Header"] --> POST["POST /ngon-ngu/ (lang, next, CSRF)"]
    POST --> VAL{"lang thuộc {'vi', 'en'}?"}
    VAL -- "Hợp lệ" --> SES["Lưu request.session['site_lang'] = lang"]
    VAL -- "Không hợp lệ" --> KEEP["Giữ nguyên session hiện tại"]
    SES & KEEP --> SAFE{"Kiểm tra next an toàn cùng host (url_has_allowed_host_and_scheme)?"}
    SAFE -- "An toàn" --> RD1["Redirect về trang hiện tại"]
    SAFE -- "URL ngoài" --> RD2["Redirect về /"]
    RD1 & RD2 --> RENDER["Mọi request tiếp theo nhận current_lang & t = UI_TEXT[current_lang]"]
    RENDER --> DB["Dữ liệu DB/Blog/SP dịch qua filter |tr:current_lang & localize_form()"]
    RENDER --> JS["Cụm từ JS đọc lang từ <html lang='...'>"]
```

## 2. Cơ Chế Phủ Kín 100% Bản Tiếng Anh
1. **Nhãn giao diện tĩnh (`UI_TEXT`):** Toàn bộ 32 template HTML dùng biến `t.*` từ context processor.
2. **Dữ liệu động từ Database (`|tr:current_lang`):** Được nạp làm builtin template filter ở `settings.py`, tự động dịch tiêu đề/tóm tắt/nội dung bài blog, sản phẩm, FAQ, hướng dẫn bồi thường, tin tuyển dụng, báo cáo nhà đầu tư, 34 tỉnh/phường/chi nhánh và kết quả tra cứu (`PolicyCertificate`, `PaymentRecord`, `ClaimRequest`).
3. **Form & JSON API:** `localize_form(form, lang)` dịch nhãn field, placeholder, lựa chọn `<select>`/`<radio>` và thông báo lỗi; API `/mang-luoi/api/wards/` và `/nha-dau-tu/api/filter/` trả sẵn dữ liệu đã dịch theo `lang`.
