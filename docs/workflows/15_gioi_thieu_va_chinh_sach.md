# WF-15: Giới Thiệu Doanh Nghiệp (`#about-1..6`) & Chính Sách Dữ Liệu Cá Nhân

- **App:** `cms` & `core` (`Award`) | **Trạng thái:** Đã triển khai
- **URL chính:** `/gioi-thieu/` (`cms:about`), `/chinh-sach/` (`cms:policy`)
- **Thành phần nguồn:** `cms/models.py` (`CompanyMilestone`, `LeadershipMember`, `PolicyDocument`), `cms/views.py` (`about_page`, `policy_page`), `templates/cms/about.html`, `templates/cms/policy.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    NAV["Người dùng chọn menu Giới thiệu hoặc Chính sách"] --> R{"Trang đích?"}
    R -- "/gioi-thieu/" --> AB["about_page truy vấn Milestones, Leadership (HĐQT/BKS/BTGĐ) & 6 Awards"]
    AB --> S1["#about-1 Giới thiệu chung & #about-2 Tầm nhìn - Sứ mệnh - Giá trị"]
    AB --> S3["#about-3 Timeline lịch sử (CompanyMilestone)"]
    AB --> S4["#about-4 Cơ cấu tổ chức (3 Tab HĐQT, BKS, BTGĐ + nút XEM THÊM / RÚT GỌN tiểu sử)"]
    AB --> S6["#about-6 Thành tựu đạt được (Award)"]

    R -- "/chinh-sach/" --> PO["policy_page tải danh sách PolicyDocument (Chính sách bảo vệ & xử lý dữ liệu cá nhân)"]
    PO --> PDF["Hiển thị nội dung & nút tải tệp PDF song ngữ nếu có pdf_file"]
```

## 2. Chi Tiết Tương Tác Giao Diện
- **Nút `XEM THÊM / RÚT GỌN` (`main.js`):** Khi bấm vào thẻ lãnh đạo tại `#about-4`, JS mở/đóng khối tiểu sử và tự động đổi nhãn sang `RÚT GỌN` / `SHOW LESS` theo ngôn ngữ `<html lang="vi|en">`.
- **Liên kết chéo từ các biểu mẫu:** Checkbox Chính sách bảo vệ dữ liệu cá nhân tại form Tuyển dụng và Bảo Tâm An mở `/chinh-sach/` bằng `target="_blank"` để không làm mất dữ liệu đang nhập.
