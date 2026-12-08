# WF-05: Hệ Thống Sản Phẩm Cá Nhân, Doanh Nghiệp & Chi Tiết Sản Phẩm

- **App:** `products` | **Trạng thái:** Đã triển khai
- **URL chính:** `/san-pham/ca-nhan/` (`products:personal_list`), `/san-pham/doanh-nghiep/` (`products:enterprise_list`), `/san-pham/doanh-nghiep/<category_slug>/` (`products:enterprise_category`), `/san-pham/<slug>/` (`products:detail`)
- **Thành phần nguồn:** `products/models.py` (`ProductCategory`, `Product`, `ProductBenefitTab`, `ProductFAQ`), `products/views.py`, `templates/products/personal_list.html`, `templates/products/enterprise_list.html`, `templates/products/enterprise_category.html`, `templates/products/product_detail.html`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    M["Người dùng chọn menu Sản phẩm"] --> T{"Nhóm sản phẩm?"}
    T -- "Cá nhân" --> P1["personal_list lọc group_type='ca-nhan' & is_active=True"]
    T -- "Doanh nghiệp" --> E1["enterprise_list liệt kê 6 nhóm doanh nghiệp"]
    E1 --> E2["Click 1 nhóm -> enterprise_category liệt kê sản phẩm thuộc nhóm"]
    P1 & E2 --> CLK["Click vào 1 sản phẩm (/san-pham/<slug>/)"]
    CLK --> BTA{"product.is_online_bta == True?"}
    BTA -- "Có (Bảo Tâm An)" --> RED["Redirect thẳng sang /bao-tam-an/dang-ky/"]
    BTA -- "Không" --> DET["Render product_detail.html"]
    DET --> S1["Sticky Nav 5 phần + Khối Đối tượng bảo hiểm"]
    DET --> S2["Tab quyền lợi (ProductBenefitTab) + Phạm vi & Loại trừ + Bồi thường"]
    DET --> S3["Tải Quy tắc PDF (rules_file) / Brochure (brochure_file) & Chi phí tham khảo"]
    DET --> S4["FAQ Accordion (ProductFAQ) & tối đa 4 Sản phẩm liên quan cùng danh mục"]
```

## 2. Ghi Chú Nghiệp Vụ
- **Điều hướng Bảo Tâm An:** `Product.get_absolute_url()` và `product_detail()` đều tự động điều hướng sản phẩm Bảo Tâm An sang luồng đăng ký mua trực tuyến (`orders:register`).
- **Tương tác giao diện:** Thanh `#bl-floating-nav` theo dõi vùng đang xem khi cuộn; các tab quyền lợi và các mục FAQ đóng/mở bằng JS thuần trong `static/js/main.js`.
