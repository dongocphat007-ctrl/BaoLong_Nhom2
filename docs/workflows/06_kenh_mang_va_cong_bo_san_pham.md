# WF-06: Kênh Môi Trường Mạng & Công Bố Sản Phẩm Mới

- **App:** `products` | **Trạng thái:** Đã triển khai
- **URL chính:** `/san-pham/moi-truong-mang/` (`products:online_list`), `/san-pham/cong-bo-moi/` (`products:disclosure_list`)
- **Thành phần nguồn:** `products/models.py` (`ProductDisclosure`), `products/views.py` (`online_list`, `disclosure_list`), `core/validators.py` (`validate_attachment_file`, `paginate_queryset`), `templates/products/disclosure_list.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    NAV["Người dùng chọn menu Sản phẩm trên môi trường mạng hoặc Công bố sản phẩm mới"] --> VIEW{"Route đích?"}
    VIEW -- "/san-pham/moi-truong-mang/" --> Q1["Lọc ProductDisclosure (disclosure_type='online')"]
    VIEW -- "/san-pham/cong-bo-moi/" --> Q2["Lọc ProductDisclosure (disclosure_type='new-product')"]
    Q1 & Q2 --> ORD["Sắp xếp mới nhất trước (-published_date, id)"]
    ORD --> PAG["Phân trang 6 bản ghi/trang (?page=...)"]
    PAG --> UI["Render disclosure_list.html kèm nút Tải tài liệu đính kèm (document_file nếu có)"]
```

## 2. Quy Tắc Kiểm Soát Tệp Đính Kèm
- Tài liệu đính kèm trên mỗi bản công bố được kiểm tra qua `validate_attachment_file` (chỉ nhận `.pdf`, `.doc`, `.docx`, `.jpg`, `.jpeg`, `.png`, tối đa `5MB`).
- Tiêu đề, tóm tắt và nội dung công bố được dịch tự động khi giao diện ở chế độ tiếng Anh (`|tr:current_lang`).
