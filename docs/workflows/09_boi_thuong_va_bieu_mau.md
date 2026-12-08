# WF-09: Hướng Dẫn Bồi Thường, Tải Biểu Mẫu & Gửi Yêu Cầu Trực Tuyến

- **App:** `claims` (liên thông tra cứu với `lookup`) | **Trạng thái:** Đã triển khai & Cập nhật theo báo cáo kiểm thử (`CN-33`, `CN-34`, `CN-35`)
- **URL chính:**
  - `/boi-thuong/` (`claims:overview`)
  - `/boi-thuong/<slug>/` (`claims:guide_detail` — slug chuẩn không hậu tố `-1`; tự động redirect `301` từ các đường dẫn cũ như `/boi-thuong/bao-hiem-xe-co-gioi-1/` và `/boi-thuong/boi-thuong-bao-hiem-suc-khoe-du-lich/`)
  - `/boi-thuong/tai-lieu/<slug>/quy-trinh/` (`claims:download_process_pdf` — trả PDF chuẩn `%PDF-1.4` HTTP 200)
  - `/boi-thuong/tai-lieu/<slug>/danh-muc-hsbt/` (`claims:download_checklist_pdf` — trả PDF chuẩn `%PDF-1.4` HTTP 200)
  - `/boi-thuong/bieu-mau/<pk>/tai-ve/` (`claims:download_form` — trả tệp `.docx` OOXML hợp lệ HTTP 200)
  - `/boi-thuong/api/xac-thuc/` (`claims:refresh_verification` — JSON làm mới câu hỏi xác thực không mất dữ liệu form)
- **Thành phần nguồn:** `claims/models.py` (`ClaimGuide` có `effective_date`, `ClaimFormFile`, `ClaimRequest`), `claims/documents.py`, `claims/verification.py`, `claims/forms.py` (`ClaimRequestForm`), `claims/views.py`, `claims/urls.py`, `core/validators.py` (`validate_vietnam_phone`, `normalize_vietnam_phone`, `validate_attachment_file`), `templates/claims/overview.html`, `templates/claims/guide_detail.html`, `templates/claims/_claim_form.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    O["Người dùng vào /boi-thuong/ (hoặc link cũ -> 301 sang slug chuẩn)"] --> G5["Hiển thị 1 tiêu đề H1 duy nhất & 5 nhóm hướng dẫn bồi thường (kèm Hotline tel: & Email mailto:)"]
    G5 --> DET["Chọn 1 nhóm -> /boi-thuong/<slug>/ hiển thị rõ 'Áp dụng từ ngày 01/07/2026', Quy trình & HSBT"]
    DET --> DL["Tải PDF Quy trình, PDF Danh mục HSBT & biểu mẫu .docx (BM 01/02/03/19/QT-CN-01, BM 04/QT-GĐBT-08...) — HTTP 200"]
    O & DET --> FORM["Điền form Yêu cầu giải quyết bồi thường (_claim_form.html): 1 tiêu đề + 1 mô tả, đính kèm ảnh/PDF (<=5MB), Honeypot & Smart Verify / Turnstile / reCAPTCHA v3"]
    FORM --> REF{"Bấm Làm mới mã?"}
    REF -- "AJAX GET /boi-thuong/api/xac-thuc/" --> NEWQ["Cập nhật câu hỏi xác thực trong session, giữ nguyên 100% dữ liệu đang nhập"]
    FORM --> JS{"JS kiểm tra client động (không lộ lỗi sẵn trong DOM tĩnh)"}
    JS -- "Trường trống / Sai SĐT / Sai Email / File > 5MB hoặc sai đuôi" --> JSE["Tạo động .bl-field-error ngay dưới trường tương ứng"]
    JS -- "Đạt client" --> POST["POST multipart/form-data -> ClaimRequestForm.is_valid()"]
    POST --> SRV{"Server kiểm tra: trường bắt buộc, SĐT VN, tệp <=5MB, Honeypot & Smart Verify / Turnstile?"}
    SRV -- "Lỗi / sai xác thực" --> ERRS["Hiển thị lỗi per-field (.errorlist) và xoay vòng mã xác thực mới"]
    SRV -- "Hợp lệ" --> SAVE["Chuẩn hóa SĐT, lưu ClaimRequest (tự sinh mã BT-YYYYMMDD-XXXX), gửi email xác nhận"]
    SAVE --> MSG["Redirect kèm thông báo mã hồ sơ để khách hàng tra cứu tại /tra-cuu/boi-thuong/"]
```

## 2. Chi Tiết Nghiệp Vụ & Điểm Đã Khắc Phục Theo Báo Cáo Kiểm Thử (`CN-33`, `CN-34`, `CN-35`)
1. **Không lặp tiêu đề & rõ ngày hiệu lực (`BUG-01`, `BUG-02`, `CN-33`):**
   - Chỉ render 1 tiêu đề chính trên trang tổng quan và trang chi tiết (loại bỏ lỗi lặp tiêu đề `Bồi thường` / `QUY TRÌNH BỒI THƯỜNG`), tinh gọn khu vực biểu mẫu thành 1 tiêu đề chính (`Yêu cầu giải quyết bồi thường trực tuyến`) + 1 mô tả phụ rõ ràng.
   - Thêm trường `ClaimGuide.effective_date` hiển thị tường minh **`Áp dụng từ ngày: 01/07/2026`** (`Effective from: 01/07/2026` ở bản `EN`).
2. **Đủ bộ tài liệu & URL chuẩn không hậu tố `-1` (`CN-33`, `CN-34`):**
   - Nhóm **Sức khỏe, Du lịch** có đủ **2 PDF** + **4 biểu mẫu DOCX**: `BM 01/QT-CN-01`, `BM 02/QT-CN-01`, `BM 03/QT-CN-01`, `BM 19/QT-CN-01`.
   - Nhóm **Xe cơ giới** dùng slug chuẩn `/boi-thuong/xe-co-gioi/` (không hậu tố `-1`, có `301` redirect nếu gọi đường dẫn cũ `/bao-hiem-xe-co-gioi-1/`) và gắn đầy đủ link tải biểu mẫu **`BM 04/QT-GĐBT-08`**.
   - Tất cả đường dẫn tải dùng slug/mã ASCII sạch, không lỗi mã hóa font tiếng Việt và luôn trả `HTTP 200` (`%PDF-1.4` hoặc `.docx` OOXML hợp lệ).
3. **Ẩn hoàn toàn thông báo lỗi khỏi DOM tĩnh (`BUG-05`):**
   - Trang GET ban đầu không chứa bất kỳ chuỗi thông báo lỗi nào trong HTML tĩnh; thông báo lỗi chỉ được render động bởi JS (`static/js/main.js`) khi người dùng gửi thiếu/sai hoặc bởi Django `.errorlist` theo từng trường sau POST.
4. **Đính kèm chứng từ & Nâng cấp chống spam thân thiện (`IMP-01`, `IMP-02`):**
   - Hỗ trợ upload chứng từ/ảnh hiện trường/hóa đơn (`.jpg`, `.jpeg`, `.png`, `.pdf`, `.doc`, `.docx`, tối đa `5MB`) có kiểm tra 2 lớp Client + Server.
   - Thay CAPTCHA ảnh chữ/số khó đọc trên mobile bằng **Smart Verify** (câu hỏi an toàn sắc nét + nút **Làm mới mã** AJAX không làm mất dữ liệu đã nhập + Honeypot), đồng thời hỗ trợ bật ngay **Cloudflare Turnstile** (`TURNSTILE_SITE_KEY`/`SECRET_KEY`) hoặc **Google reCAPTCHA v3** (`RECAPTCHA_V3_SITE_KEY`/`SECRET_KEY`) qua biến môi trường.
5. **Email xác nhận an toàn & Liên kết nhanh (`tel:` / `mailto:`):**
   - Cấu hình `EMAIL_BACKEND` mặc định dùng `console.EmailBackend` ở môi trường cục bộ (tránh lỗi SMTP 500) và tự động gửi email xác nhận kèm mã `BT-YYYYMMDD-XXXX` khi gửi thành công; mọi Hotline (`1900 545517`) và Email (`info@baohiembaolong.vn`) đều dùng chuẩn `tel:` / `mailto:` và dịch đầy đủ sang tiếng Anh (`VN ↔ EN`).
