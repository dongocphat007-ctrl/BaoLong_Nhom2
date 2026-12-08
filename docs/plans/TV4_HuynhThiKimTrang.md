# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV4: **Huỳnh Thị Kim Trang**

- **Thành viên:** `TV4` — **Huỳnh Thị Kim Trang** | **Vai trò:** Kiểm thử Mạng lưới, Tuyển dụng - Đại lý & Nhà đầu tư
- **Khối lượng kiểm thử trên Website Bảo Long:** **3 Phần** | **4 Chức năng lớn** | **15 mã CN gốc** *(tách **18** luồng kiểm thử chi tiết ở `CN-46a/b`, `CN-47a/b`, `CN-49a/b`)*
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/mang-luoi & /tuyen-dung-dai-ly/ & /nha-dau-tu
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 7: Mạng lưới Chi nhánh Toàn quốc | `L11` — 11. Mạng lưới (Lọc 25 Tỉnh/Xã, Bản đồ & 46+ Đơn vị) | **3** | `CN-40, CN-41, CN-42` |
| Phần 8: Tuyển dụng - Đại lý | `L12` — 12. Tuyển dụng (5 vị trí 2026, Lọc, Chi tiết & Upload CV < 1MB) | **4** *(tách 5 luồng)* | `CN-43, CN-44, CN-45, CN-46a, CN-46b` |
| Phần 8: Tuyển dụng - Đại lý | `L13` — 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã) | **3** *(tách 5 luồng)* | `CN-47a, CN-47b, CN-48, CN-49a, CN-49b` |
| Phần 9: Quan hệ Nhà đầu tư | `L14` — 14. Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF & Microsite BCTN) | **5** | `CN-50, CN-51, CN-52, CN-53, CN-54` |

---

## 2. Chi tiết từng Phần, Chức năng lớn & Từng Chức năng nhỏ hơn cần kiểm thử

### Phần 7: Mạng lưới Chi nhánh Toàn quốc *(Gồm: 1 Chức năng lớn · 3 Chức năng nhỏ hơn)*

#### Chức năng lớn `L11`: 11. Mạng lưới (Lọc 25 Tỉnh/Xã, Bản đồ & 46+ Đơn vị) *(gồm **3** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-40` | Bộ lọc liên động 2 cấp Tỉnh/Thành phố (25 tỉnh) -> Xã/Phường | Chọn Tỉnh -> dropdown Xã/Phường tự cập nhật tương ứng, bấm Tìm kiếm kiểm tra kết quả khớp và ca 0 kết quả | https://baolonginsurance.com.vn/mang-luoi |
| `CN-41` | Bản đồ Google Maps tương tác & Chỉ đường | Kiểm tra hiển thị bản đồ, marker chi nhánh, phóng to/thu nhỏ, chuyển chế độ Vệ tinh & ghi nhận lỗi Console/Network nếu có | https://baolonginsurance.com.vn/mang-luoi |
| `CN-42` | Danh sách Trụ sở chính & 46+ đơn vị thành viên | Kiểm tra địa chỉ (185 Điện Biên Phủ), SĐT, Hotline trên danh sách mạng lưới và độ khớp với Footer / Liên hệ | https://baolonginsurance.com.vn/mang-luoi |

### Phần 8: Tuyển dụng - Đại lý *(Gồm: 2 Chức năng lớn · 7 mã CN gốc / 10 luồng kiểm thử)*

#### Chức năng lớn `L12`: 12. Tuyển dụng (5 vị trí 2026, Lọc, Chi tiết & Upload CV < 1MB) *(gồm **4** mã CN gốc / **5** luồng)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-43` | Bộ lọc Tuyển dụng (Khu vực, Năm) & Bảng 5 vị trí đang mở | 2 dropdown Khu vực/Năm + nút TÌM KIẾM và bảng danh sách 5 vị trí tuyển dụng (01–05) kèm hạn nộp 31/12/2026 | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-44` | Mở rộng chi tiết tin Tuyển dụng | Click vào dòng vị trí mở accordion xem Điều kiện tuyển dụng, Mô tả công việc, Đơn vị & Email nhận hồ sơ b.ns@baohiembaolong.vn | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-45` | Form Nộp hồ sơ ứng tuyển qua iframe nội tuyến (JobApplyDialog.aspx) | Mở dòng vị trí xổ accordion chứa sẵn `<iframe src="/Recruitment/JobApplyDialog.aspx">`; các trường Họ tên/SĐT/Email/Nội dung, Checkbox Chính sách bảo mật, CAPTCHA, nút GỬI (Desktop không có nút ỨNG TUYỂN) & lỗi JS TypeError | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-46a` | Upload CV đính kèm (.rar/.zip/.doc/.docx/.pdf, < 1MB) | Kiểm tra tại `File đính kèm 1` trong iframe JobApplyDialog.aspx: từ chối file sai định dạng (.exe/.png/.jpg), file >= 1MB và chấp nhận PDF < 1MB (không bấm gửi thật) | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-46b` | Carousel Tin tức nhân sự & Khối Chính sách nhân sự | Kiểm tra carousel Tin tức nhân sự (6 bài Swiper, nút Next/Prev) và nội dung Chính sách nhân sự cuối trang | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |

#### Chức năng lớn `L13`: 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã) *(gồm **3** mã CN gốc / **5** luồng)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-47a` | Trang Đại lý: Sticky Nav 5 mục (#section-1..#section-5), Quyền lợi & E-learning | Bấm 5 liên kết Sticky Nav (#section-1..#section-5) cuộn đúng vùng: Đại lý Bảo Long, Quyền lợi hoa hồng, Huấn luyện / E-learning, FAQ & Đăng ký | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-47b` | Trang Đại lý: 3 FAQ Accordion đóng/mở | Bấm đóng/mở lần lượt cả 3 câu hỏi thường gặp trong #section-4 (lưu ý chính tả câu 1) | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-48` | Form Đăng ký làm đại lý: Bộ lọc 34 Tỉnh/Thành -> Phường/Xã | Kiểm tra danh sách 34 Tỉnh/Thành ở mục Đại lý và chọn Tỉnh -> Phường/Xã cập nhật động | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-49a` | Form Đăng ký làm đại lý: SĐT, Email, CMND/CCCD, Datepicker Ngày cấp, Giới tính & Mục đích | Kiểm tra validate SĐT, Email, Số CMND/CCCD; lịch Telerik Ngày cấp, Giới tính radio (Nam/Nữ/Không xác định), Nơi cấp & Mục đích tham gia | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-49b` | Form Đăng ký làm đại lý: CAPTCHA & Rà soát cuối form (không có checkbox điều khoản) | Kiểm tra CAPTCHA, nút GỬI và xác nhận thực tế cuối form hiện KHÔNG có checkbox điều khoản/chính sách dữ liệu cá nhân | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |

### Phần 9: Quan hệ Nhà đầu tư *(Gồm: 1 Chức năng lớn · 5 Chức năng nhỏ hơn)*

#### Chức năng lớn `L14`: 14. Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF & Microsite BCTN) *(gồm **5** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-50` | 5 chuyên mục Nhà đầu tư (#section-1 đến #section-5) | #section-1 Báo cáo TC, #section-2 BCTN, #section-3 Thông tin cổ đông, #section-4 Quản trị rủi ro, #section-5 Điều lệ | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-51` | Bộ lọc động theo Năm từng mục (BCTC 2026->2015, BCTN 2025->2017, Cổ đông 2026->2020, QTRR 2026->2023, Tất cả) | Chọn từng Năm trong dropdown 5 chuyên mục (ví dụ BCTC 2026->2015 / mẫu 2025->Tất cả) để xác nhận danh sách cập nhật đúng theo năm | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-52` | Tải file PDF Báo cáo tài chính, Quản trị rủi ro & Điều lệ lần 14 | Mở/tải các tệp PDF kiểm tra tình trạng HTTP 200, nội dung hiển thị đúng tiêu đề | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-53` | Báo cáo thường niên (bctn20xx) & Rà soát link mẫu giả (Thông tin cổ đông / BCTC) | Kiểm tra các link BCTN 2022–2025 (`bctn20xx`) & 2017–2021 (PDF), phát hiện link mẫu giả `file-examples.com` (Cổ đông 2020–2022) & `africau.edu` (BCTC Quý I/2022) | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-54` | Khớp 5 liên kết cột Nhà đầu tư dưới Footer tới đúng #section-1..#section-5 | Kiểm tra link Quản trị rủi ro và Điều lệ ở Footer có đang bị tráo #section-4/#section-5 không | https://baolonginsurance.com.vn/nha-dau-tu |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Mở Chrome DevTools (`Console` + `Network`) để bắt lỗi API `ip-api.io` (`401`) trên Mạng lưới và lỗi JS `TypeError` trong các iframe `JobApplyDialog.aspx`.
2. Rà soát **Phần 7** (`L11` gồm `3` CN nhỏ): kiểm tra bộ lọc liên động 2 cấp `25 Tỉnh/Thành -> Xã/Phường`, danh sách Trụ sở chính & 46+ đơn vị thành viên và Google Maps trên `/mang-luoi`.
3. Rà soát **Phần 8** (`L12` gồm `4` mã gốc/`5` luồng, `L13` gồm `3` mã gốc/`5` luồng): lọc Tuyển dụng (Khu vực/Năm), mở chi tiết 5 vị trí đang tuyển, kiểm tra form nộp hồ sơ inline iframe `JobApplyDialog.aspx` (bắt lỗi sai đuôi file, file `>= 1MB`, chấp nhận `.pdf < 1MB` mà không gửi spam thật) + carousel Tin tức nhân sự; sang `/tuyen-dung-dai-ly/dai-ly` kiểm tra Sticky Nav 5 mục (`#section-1..#section-5`), 3 FAQ, lọc `34 Tỉnh/Thành -> Phường/Xã`, validate SĐT/Email/CMND/CCCD, Datepicker Ngày cấp và ghi nhận thực tế form không có checkbox điều khoản.
4. Rà soát **Phần 9** (`L14` gồm `5` CN nhỏ): đếm đủ 5 chuyên mục Nhà đầu tư (`#section-1..#section-5`), lọc `Năm` theo đúng dải từng mục (`BCTC 2026->2015`, `BCTN 2025->2017`, `Cổ đông 2026->2020`, `QTRR 2026->2023`, `Tất cả`), tải PDF thực tế, kiểm tra microsite BCTN (`bctn2022–2025`), các link mẫu giả `file-examples.com` (Cổ đông 2020–2022) / `africau.edu` (BCTC Quý I/2022) và link Footer đang tráo `#section-4/#section-5`.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV4`

- `TC-NET-01` — *Mạng lưới*: Kiểm tra hiển thị trang Mạng lưới (/mang-luoi): Google Maps, Danh sách chi nhánh & Console
- `TC-NET-02` — *Mạng lưới*: Kiểm tra bộ lọc liên động Tỉnh/Thành phố (25 tỉnh) -> Xã/Phường trên Mạng lưới
- `TC-NET-03` — *Mạng lưới*: Kiểm tra trạng thái không có kết quả lọc & đối chiếu nhất quán Trụ sở chính/Hotline
- `TC-HR-01` — *Tuyển dụng*: Kiểm tra trang Tuyển dụng (/tuyen-dung-dai-ly/tuyen-dung): Bộ lọc, Bảng 5 vị trí & Accordion
- `TC-HR-02` — *Tuyển dụng (Form iframe)*: Kiểm tra Form ứng tuyển inline JobApplyDialog.aspx: Trường bắt buộc, Checkbox bảo mật & CAPTCHA
- `TC-HR-03` — *Tuyển dụng (Upload CV)*: Kiểm tra validate File đính kèm 1 (rar, zip, doc, docx, pdf, <1MB) trong Form ứng tuyển
- `TC-HR-04` — *Đại lý*: Kiểm tra trang Đại lý (/tuyen-dung-dai-ly/dai-ly): Sticky Nav 5 mục & 3 FAQ Accordion
- `TC-HR-05` — *Đại lý (Form đăng ký)*: Kiểm tra Form Đăng ký làm đại lý: Cascading 34 Tỉnh -> Phường/Xã, Telerik Datepicker & Validation SĐT/Email/CMND/CCCD
- `TC-IR-01` — *Nhà đầu tư*: Kiểm tra trang Nhà đầu tư (/nha-dau-tu): Đủ 5 chuyên mục & Lọc Năm động theo dải từng mục (`2026–2015`, `2025–2017`, `2026–2020`, `2026–2023`)
- `TC-IR-02` — *Nhà đầu tư (Tài liệu PDF)*: Kiểm tra tải PDF Báo cáo tài chính, Báo cáo quản trị rủi ro & Điều lệ (sửa đổi lần 14)
- `TC-IR-03` — *Nhà đầu tư (Microsite & Link Audit)*: Kiểm tra Microsite Báo cáo thường niên (`bctn2022–2025`) & rà soát link mẫu giả (`file-examples.com`, `africau.edu`)
- `TC-IR-04` — *Nhà đầu tư (Anchor Footer)*: Kiểm tra điều hướng từ Footer cột 'Nhà đầu tư' tới đúng `#section-1..#section-5`

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
