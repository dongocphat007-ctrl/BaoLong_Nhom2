# WF-12: Tuyển Dụng (5 Vị Trí 2026) & Nộp Hồ Sơ CV Trực Tuyến (`< 1MB`)

- **App:** `recruitment` | **Trạng thái:** Đã triển khai
- **URL chính:** `/tuyen-dung/` (`recruitment:job_list`), `/tuyen-dung-dai-ly/tuyen-dung/` (`recruitment:job_list_alias`), `/tuyen-dung/<pk>/` (`recruitment:job_detail`)
- **Thành phần nguồn:** `recruitment/models.py` (`JobPosting`, `JobApplication`), `recruitment/forms.py` (`JobApplicationForm`), `recruitment/views.py` (`job_list`, `job_detail`), `core/validators.py` (`validate_cv_file`, `validate_vietnam_phone`), `templates/recruitment/job_list.html`, `templates/recruitment/job_detail.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    L["Người dùng mở /tuyen-dung/ hoặc /tuyen-dung-dai-ly/tuyen-dung/"] --> TBL["Hiển thị bộ lọc Khu vực/Năm, bảng 5 vị trí 2026 (STT 01-05, hạn 31/12/2026), Carousel Tin tức nhân sự & Chính sách nhân sự"]
    TBL --> EXP{"Thao tác người dùng"}
    EXP -- "Bấm Chi tiết & Ứng tuyển" --> ACC["Xổ Accordion inline (#job-panel-<pk>) xem Điều kiện, Mô tả, Email b.ns@baohiembaolong.vn & Form nộp CV ngay trong bảng"]
    EXP -- "Bấm Mở trang riêng" --> PAG["Mở trang /tuyen-dung/<pk>/ (job_detail.html)"]
    ACC & PAG --> FILE["Chọn tệp tại File đính kèm (cv_file)"]
    FILE --> JSV{"JS kiểm tra client: đuôi thuộc .rar/.zip/.doc/.docx/.pdf & < 1MB?"}
    JSV -- "Sai đuôi (.exe/.jpg) hoặc >= 1MB" --> JSE["Xóa tệp chọn & báo lỗi ngay tại trình duyệt (.bl-file-error)"]
    JSV -- "Hợp lệ" --> POST["Tick đồng ý Chính sách DL cá nhân (mở /chinh-sach/ tab mới) -> POST Form"]
    POST --> SRV{"JobApplicationForm.is_valid() (Server kiểm tra SĐT, validate_cv_file, agreed_privacy)?"}
    SRV -- "Lỗi" --> ERRS["Hiển thị thông báo lỗi tại trường sai"]
    SRV -- "Đạt" --> SAVE["Lưu JobApplication + Thông báo thành công"]
```

## 2. Quy Tắc Kiểm Soát & Thống Nhất Tài Liệu
- **Đủ 5 vị trí 2026 (`01–05`):** Khớp đúng số lượng và hạn nộp `31/12/2026` theo báo cáo đối chiếu `TC-HR-01` & website chính.
- **Kiểm tra tệp hai lớp (`Client + Server`):** Cả JS trình duyệt lẫn `validate_cv_file` đều chặn mọi tệp ngoài `.rar`, `.zip`, `.doc`, `.docx`, `.pdf` và chặn tuyệt đối tệp dung lượng `>= 1MB` (`1,048,576` bytes).
- **Không dùng popup bị chặn / không lỗi TypeError:** Form nhúng sẵn bằng Accordion inline sạch ngay trong Django template (kèm CSRF token).
