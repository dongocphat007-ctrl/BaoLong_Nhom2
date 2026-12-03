# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV4: **Huỳnh Thị Kim Trang**

- **Thành viên:** `TV4` — **Huỳnh Thị Kim Trang** | **Vai trò:** Kiểm thử Mạng lưới, Tuyển dụng - Đại lý & Nhà đầu tư
- **Khối lượng kiểm thử trên Website Bảo Long:** **3 Phần** | **4 Chức năng lớn** | **15 Chức năng nhỏ hơn**
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/mang-luoi & /tuyen-dung-dai-ly/ & /nha-dau-tu
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 7: Mạng lưới Chi nhánh Toàn quốc | `L11` — 11. Mạng lưới (Lọc 25 Tỉnh/Xã, Bản đồ & 46+ Đơn vị) | **3** | `CN-40, CN-41, CN-42` |
| Phần 8: Tuyển dụng - Đại lý | `L12` — 12. Tuyển dụng (Lọc vị trí, Chi tiết & Upload CV < 1MB) | **4** | `CN-43, CN-44, CN-45, CN-46` |
| Phần 8: Tuyển dụng - Đại lý | `L13` — 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã) | **3** | `CN-47, CN-48, CN-49` |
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

### Phần 8: Tuyển dụng - Đại lý *(Gồm: 2 Chức năng lớn · 7 Chức năng nhỏ hơn)*

#### Chức năng lớn `L12`: 12. Tuyển dụng (Lọc vị trí, Chi tiết & Upload CV < 1MB) *(gồm **4** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-43` | Bộ lọc Tuyển dụng (Khu vực, Năm) & Bảng vị trí đang mở | 2 dropdown Khu vực/Năm + nút TÌM KIẾM và bảng danh sách vị trí tuyển dụng kèm hạn nộp hồ sơ | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-44` | Mở rộng chi tiết tin Tuyển dụng | Click vào dòng vị trí xem Điều kiện tuyển dụng, Mô tả công việc, Đơn vị & Email nhận hồ sơ b.ns@baohiembaolong.vn | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-45` | Form Nộp hồ sơ ứng tuyển qua iframe (JobApplyDialog.aspx) | Nút ỨNG TUYỂN, các trường Họ tên/SĐT/Email/Nội dung, Checkbox Chính sách bảo mật, CAPTCHA & kiểm tra lỗi JS TypeError | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `CN-46` | Upload CV đính kèm (.rar/.zip/.doc/.docx/.pdf, < 1MB) & Carousel nhân sự | Kiểm tra từ chối file sai định dạng (.exe/.png), file > 1MB, chấp nhận PDF < 1MB (chưa bấm gửi thật) & carousel tin nhân sự | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |

#### Chức năng lớn `L13`: 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã) *(gồm **3** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-47` | Trang Đại lý: Sticky Nav 5 mục, Quyền lợi, E-learning & 3 FAQ | 5 liên kết Sticky Nav nhảy đúng mục: Đại lý Bảo Long, Quyền lợi hoa hồng, E-learning, 3 FAQ đóng/mở, Đăng ký | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-48` | Form Đăng ký làm đại lý: Bộ lọc 34 Tỉnh/Thành -> Phường/Xã | Kiểm tra danh sách 34 Tỉnh/Thành ở mục Đại lý và chọn Tỉnh -> Phường/Xã cập nhật động | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `CN-49` | Form Đăng ký làm đại lý: CMND/CCCD, Datepicker Ngày cấp, Giới tính & CAPTCHA | Kiểm tra lịch Telerik Ngày cấp, Giới tính radio, Nơi cấp, Mục đích tham gia, Checkbox điều khoản & CAPTCHA | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |

### Phần 9: Quan hệ Nhà đầu tư *(Gồm: 1 Chức năng lớn · 5 Chức năng nhỏ hơn)*

#### Chức năng lớn `L14`: 14. Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF & Microsite BCTN) *(gồm **5** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-50` | 5 chuyên mục Nhà đầu tư (#section-1 đến #section-5) | #section-1 Báo cáo TC, #section-2 BCTN, #section-3 Thông tin cổ đông, #section-4 Quản trị rủi ro, #section-5 Điều lệ | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-51` | Bộ lọc động theo Năm (2026 -> 2015, Tất cả) | Chọn từng Năm trong dropdown từng chuyên mục để xác nhận danh sách báo cáo cập nhật đúng theo năm | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-52` | Tải file PDF Báo cáo tài chính, Quản trị rủi ro & Điều lệ lần 14 | Mở/tải các tệp PDF kiểm tra tình trạng HTTP 200, nội dung hiển thị đúng tiêu đề | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-53` | Báo cáo thường niên (bctn20xx) & Rà soát link Thông tin cổ đông | Kiểm tra các link BCTN 2017–2025 và phát hiện các link tài liệu giả file-examples.com còn sót ở mục Thông tin cổ đông | https://baolonginsurance.com.vn/nha-dau-tu |
| `CN-54` | Khớp 5 liên kết cột Nhà đầu tư dưới Footer tới đúng #section-1..#section-5 | Kiểm tra link Quản trị rủi ro và Điều lệ ở Footer có đang bị tráo #section-4/#section-5 không | https://baolonginsurance.com.vn/nha-dau-tu |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Mở Chrome DevTools (`Console` + `Network`) để bắt lỗi API bản đồ Google Maps (`401`) và lỗi JS trong các popup/iframe.
2. Rà soát **Phần 7** (`L11` gồm `3` CN nhỏ): kiểm tra bộ lọc liên động 2 cấp `25 Tỉnh/Thành -> Xã/Phường`, danh sách Trụ sở chính & 46+ đơn vị thành viên và Google Maps trên `/mang-luoi`.
3. Rà soát **Phần 8** (`L12` `4` CN nhỏ, `L13` `3` CN nhỏ): lọc Tuyển dụng (Khu vực/Năm), mở chi tiết việc làm, kiểm tra form nộp hồ sơ `JobApplyDialog.aspx` (bắt lỗi sai đuôi file, file `> 1MB`, chấp nhận `.pdf < 1MB` mà không gửi spam thật); sang `/tuyen-dung-dai-ly/dai-ly` kiểm tra Sticky Nav 5 mục, 3 FAQ, lọc `34 Tỉnh/Thành -> Phường/Xã` và Datepicker Ngày cấp CMND/CCCD.
4. Rà soát **Phần 9** (`L14` gồm `5` CN nhỏ): đếm đủ 5 chuyên mục Nhà đầu tư (`#section-1..#section-5`), lọc `Năm` (`2026->2015`, `Tất cả`), tải PDF thực tế, kiểm tra microsite BCTN (`bctn20xx`), các link mẫu giả `file-examples.com` ở Thông tin cổ đông và link từ Footer.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV4`

- `TC-NET-01` — *Mạng lưới*: Kiểm tra hiển thị trang Mạng lưới (/mang-luoi): Google Maps, Danh sách chi nhánh & Console
- `TC-NET-02` — *Mạng lưới*: Kiểm tra bộ lọc liên động Tỉnh/Thành phố (25 tỉnh) -> Xã/Phường trên Mạng lưới
- `TC-NET-03` — *Mạng lưới*: Kiểm tra trạng thái không có kết quả lọc & đối chiếu nhất quán Trụ sở chính/Hotline
- `TC-HR-01` — *Tuyển dụng*: Kiểm tra trang Tuyển dụng (/tuyen-dung-dai-ly/tuyen-dung): Bộ lọc, Bảng vị trí & Accordion
- `TC-HR-02` — *Tuyển dụng (Form iframe)*: Kiểm tra Form ứng tuyển JobApplyDialog.aspx: Trường bắt buộc, Checkbox bảo mật & CAPTCHA
- `TC-HR-03` — *Tuyển dụng (Upload CV)*: Kiểm tra validate File đính kèm 1 (rar, zip, doc, docx, pdf, <1MB) trong Form ứng tuyển
- `TC-HR-04` — *Đại lý*: Kiểm tra trang Đại lý (/tuyen-dung-dai-ly/dai-ly): Sticky Nav 5 mục & 3 FAQ Accordion
- `TC-HR-05` — *Đại lý (Form đăng ký)*: Kiểm tra Form Đăng ký làm đại lý: Cascading 34 Tỉnh -> Phường/Xã, Telerik Datepicker & Validation
- `TC-IR-01` — *Nhà đầu tư*: Kiểm tra trang Nhà đầu tư (/nha-dau-tu): Đủ 5 chuyên mục & Lọc Năm động (AJAX)
- `TC-IR-02` — *Nhà đầu tư (Tài liệu PDF)*: Kiểm tra tải PDF Báo cáo tài chính, Báo cáo quản trị rủi ro & Điều lệ (sửa đổi lần 14)
- `TC-IR-03` — *Nhà đầu tư (Microsite & Link Audit)*: Kiểm tra Microsite Báo cáo thường niên (bctn2022–2025) & rà soát link mẫu giả ở Thông tin cổ đông
- `TC-IR-04` — *Nhà đầu tư (Anchor Footer)*: Kiểm tra điều hướng từ Footer cột 'Nhà đầu tư' tới đúng #section-1..#section-5

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
