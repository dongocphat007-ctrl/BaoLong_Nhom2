# WF-16: Tin Tức - Sự Kiện (4 Chuyên Mục) & Liên Hệ Khách Hàng

- **App:** `cms` | **Trạng thái:** Đã triển khai
- **URL chính:** `/tin-tuc/` (`cms:news_list`), `/tin-tuc/<category_slug>/` (`cms:news_category`), `/tin-tuc/bai-viet/<slug>/` (`cms:news_detail`), `/lien-he/` (`cms:contact`)
- **Thành phần nguồn:** `cms/models.py` (`NewsCategory`, `Article`, `ContactDocument`, `ContactMessage`), `cms/forms.py` (`ContactForm`), `cms/views.py` (`news_list`, `news_detail`, `contact_page`), `core/validators.py` (`paginate_queryset`, `validate_vietnam_phone`), `templates/cms/news_list.html`, `templates/cms/news_detail.html`, `templates/cms/contact.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    M["Người dùng mở Tin tức - Sự kiện hoặc Liên hệ"] --> R{"Phân hệ?"}

    R -- "/tin-tuc/ hoặc /tin-tuc/<cat>/" --> NL["news_list lọc 4 chuyên mục (Tin nổi bật, Hoạt động, Công ty, Cổ đông) & phân trang 6 bài/trang (?page=...)"]
    NL --> DET["Click bài viết -> /tin-tuc/bai-viet/<slug>/ (news_detail)"]
    DET --> REL["Hiển thị Breadcrumb 3 cấp, nội dung (dịch VN/EN qua |tr), nút CTA ngoài nếu có & 5 Tin liên quan"]

    R -- "/lien-he/" --> CON["contact_page hiển thị thông tin trụ sở (185 Điện Biên Phủ, 1900 545517), 2 PDF quy trình (ContactDocument) & ContactForm"]
    CON --> POST["POST ContactForm (Họ tên, SĐT, Email, Nội dung)"]
    POST --> VAL{"validate_vietnam_phone & email hợp lệ?"}
    VAL -- "Sai định dạng / bỏ trống" --> ERR["Hiển thị lỗi ngay dưới trường tương ứng"]
    VAL -- "Hợp lệ" --> SAV["Lưu ContactMessage & thông báo tiếp nhận"]
```

## 2. Quy Tắc Hiển Thị & Song Ngữ
- **Tin tức đa ngôn ngữ (`|tr:current_lang`):** Toàn bộ chuyên mục (`NewsCategory`), tiêu đề, tóm tắt và nội dung đầy đủ của các bài viết `Article` đều chuyển sang tiếng Anh khi chọn `EN`.
- **An toàn Console:** Không nhúng script MXH bên thứ ba gây `ReferenceError: idjs is not defined`.
- **Liên kết 2 quy trình CSKH & Click-to-call/Mailto:** *Quy trình tiếp nhận yêu cầu khách hàng* và *Quy trình ưu tiên đối với khách hàng dễ bị tổn thương* hiển thị kèm liên kết tải PDF nếu có tệp đính kèm; số điện thoại chuẩn quốc tế `+84 28 3823 9219`, Hotline `1900 545517` dùng liên kết `tel:` và Email dùng `mailto:`.
