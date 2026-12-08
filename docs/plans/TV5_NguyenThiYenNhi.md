# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV5: **Nguyễn Thị Yến Nhi**

- **Thành viên:** `TV5` — **Nguyễn Thị Yến Nhi** | **Vai trò:** Kiểm thử Giới thiệu, Chính sách, Tin tức, Liên hệ & Responsive / Audit
- **Khối lượng kiểm thử trên Website Bảo Long:** **2 Phần** | **4 Chức năng lớn** | **14 Chức năng nhỏ hơn**
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/gioi-thieu & /chinh-sach & /tin-tuc & /lien-he
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 10: Giới thiệu Doanh nghiệp & Chính sách | `L15` — 15. Trang Giới thiệu (5 phân đoạn #about-1..4, #about-6) | **4** | `CN-55, CN-56, CN-57, CN-58` |
| Phần 10: Giới thiệu Doanh nghiệp & Chính sách | `L16` — 16. Chính sách Bảo vệ & Xử lý Dữ liệu cá nhân | **2** | `CN-59, CN-60` |
| Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng | `L17` — 17. Tin tức - Sự kiện (4 chuyên mục, Phân trang & Chi tiết) | **2** | `CN-61, CN-62` |
| Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng | `L18` — 18. Liên hệ & Kiểm thử Responsive / Cross-Browser / Hiệu năng | **6** | `CN-63, CN-64, CN-65, CN-66, CN-67, CN-68` |

---

## 2. Chi tiết từng Phần, Chức năng lớn & Từng Chức năng nhỏ hơn cần kiểm thử

### Phần 10: Giới thiệu Doanh nghiệp & Chính sách *(Gồm: 2 Chức năng lớn · 6 Chức năng nhỏ hơn)*

#### Chức năng lớn `L15`: 15. Trang Giới thiệu (5 phân đoạn #about-1..4, #about-6) *(gồm **4** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-55` | Banner 31 năm, #about-1 Giới thiệu chung & #about-2 Tầm nhìn - Sứ mệnh - Giá trị | Kiểm tra hiển thị hình ảnh banner 31 năm, nội dung giới thiệu chung và 3 thẻ giá trị cốt lõi | https://baolonginsurance.com.vn/gioi-thieu |
| `CN-56` | #about-3 Timeline lịch sử hình thành (15 mốc từ 1995 -> 2025) | Kiểm tra đủ 15 mốc lịch sử 1995–2025 kèm hình ảnh minh họa, bố cục không bị đè chữ | https://baolonginsurance.com.vn/gioi-thieu |
| `CN-57` | #about-4 Cơ cấu tổ chức (3 Tab & nút XEM THÊM / RÚT GỌN) | Chuyển đổi 3 Tab (HĐQT, Ban kiểm soát, Ban Tổng Giám đốc) và bấm XEM THÊM / RÚT GỌN tiểu sử lãnh đạo | https://baolonginsurance.com.vn/gioi-thieu |
| `CN-58` | #about-6 Thành tựu đạt được & Tải PDF giải thưởng | Kiểm tra mục thành tựu, bấm tải file PDF giải thưởng tiêu biểu xác nhận mở được không 404 | https://baolonginsurance.com.vn/gioi-thieu |

#### Chức năng lớn `L16`: 16. Chính sách Bảo vệ & Xử lý Dữ liệu cá nhân *(gồm **2** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-59` | Hiển thị & Tải file PDF song ngữ Chính sách dữ liệu cá nhân | Mở /chinh-sach kiểm tra PDF Chính sách bảo vệ và xử lý dữ liệu cá nhân song ngữ VN/EN | https://baolonginsurance.com.vn/chinh-sach |
| `CN-60` | Liên kết Chính sách từ Menu chính, Footer và Checkbox ở các Form | Kiểm tra mọi liên kết dẫn tới trang Chính sách đều mở đúng tệp PDF mới nhất, có mở tab mới khi đang nhập form | https://baolonginsurance.com.vn/chinh-sach |

### Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng *(Gồm: 2 Chức năng lớn · 8 Chức năng nhỏ hơn)*

#### Chức năng lớn `L17`: 17. Tin tức - Sự kiện (4 chuyên mục, Phân trang & Chi tiết) *(gồm **2** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-61` | 4 chuyên mục Tin tức & Phân trang số (?pagenumber=...) | Chuyển qua lại 4 mục (Tin nổi bật, Hoạt động, Công ty, Cổ đông) và bấm trang 1, 2, 3... kiểm tra đổi bài viết | https://baolonginsurance.com.vn/tin-tuc |
| `CN-62` | Trang chi tiết bài viết (Breadcrumb, Chia sẻ MXH, 5 Tin liên quan) | Kiểm tra Breadcrumb 3 cấp, tiêu đề H1, ngày đăng, nút chia sẻ Facebook/Pinterest/Twitter, 5 tin liên quan & Console idjs | https://baolonginsurance.com.vn/tin-tuc |

#### Chức năng lớn `L18`: 18. Liên hệ & Kiểm thử Responsive / Cross-Browser / Hiệu năng *(gồm **6** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-63` | Trang Liên hệ: Thông tin trụ sở & Tải 2 PDF Quy trình khách hàng | Địa chỉ 185 Điện Biên Phủ (`TP. Hồ Chí Minh`), Hotline `1900 545517` (`tel:`), Email `info@baohiembaolong.vn` (`mailto:`), ĐT đối chiếu chuẩn quốc tế `+84 28 3823 9219` (web gốc `+84 02838239219`) và tải 2 PDF quy trình | https://baolonginsurance.com.vn/lien-he |
| `CN-64` | Form Liên hệ trực tuyến (Validate & Bảo mật đầu vào) | Kiểm tra Họ tên, SĐT, Email, Nội dung, CAPTCHA khi bỏ trống, nhập sai Email/SĐT, chuỗi HTML/XSS (không spam gửi thật) | https://baolonginsurance.com.vn/lien-he |
| `CN-65` | Giao diện Mobile (375x812) & Ngăn kéo #mobileMenu | Kiểm tra nút menu 3 gạch mở #mobileMenu (ô tìm kiếm + 11 menu), không bị tràn ngang và 4 nút nổi không che mất nút form | https://baolonginsurance.com.vn/ |
| `CN-66` | Giao diện Tablet (768x1024) trên các bảng & cổng phụ | Kiểm tra bảng quyền lợi, bảng tuyển dụng, form đại lý, bản đồ Mạng lưới và 3 cổng phụ hiển thị gọn không vỡ khung | https://baolonginsurance.com.vn/ |
| `CN-67` | Tương thích Chrome vs Edge & Rà soát JS Console / Network 404/401 | So sánh hiển thị giữa Chrome và Edge; thống kê các lỗi Console (idjs, TypeError) và tài nguyên 401/404 thực tế trên site | https://baolonginsurance.com.vn/ |
| `CN-68` | Hiệu năng tải trang (Slow 3G) & Chuẩn HTTPS / Mixed Content | Kiểm tra thời gian tải Trang chủ / Sản phẩm trên Slow 3G và tìm các link dùng http:// (Mixed Content) còn sót | https://baolonginsurance.com.vn/ |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Chuẩn bị Chrome (Desktop `1440x900` + DevTools Device Mode `375x812`, `768x1024`, Throttle `Slow 3G`) và Microsoft Edge để kiểm thử đa thiết bị.
2. Rà soát **Phần 10** (`L15` `4` CN nhỏ, `L16` `2` CN nhỏ): kiểm tra trang Giới thiệu đủ 5 đoạn (`#about-1`..`#about-4` gồm Timeline 15 mốc 1995–2025, 3 Tab Cơ cấu tổ chức + nút `XEM THÊM / RÚT GỌN`, `#about-6` Thành tựu + tải PDF) và trang Chính sách (file PDF song ngữ dữ liệu cá nhân + link đồng bộ).
3. Rà soát **Phần 11** (`L17` `2` CN nhỏ, `L18` `6` CN nhỏ): rà 4 chuyên mục Tin tức + phân trang `?pagenumber=...` + chi tiết bài viết (Breadcrumb 3 cấp, chia sẻ MXH, 5 tin liên quan, Console `idjs`); rà trang Liên hệ (thông tin trụ sở, 2 PDF Quy trình KH, validate Form Liên hệ không spam CAPTCHA thật).
4. Chạy kiểm thử chéo nền tảng cho cả website: Mobile (`375x812` `#mobileMenu`), Tablet (`768x1024`), Chrome vs Edge (ghi nhận lỗi Console/404/401), tốc độ trên `Slow 3G` và chuẩn `HTTPS` / Mixed Content; tick hoàn thành trên **Tab 3** và **Tab 2** Google Sheet.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV5`

- `TC-ABOUT-01` — *Giới thiệu*: Kiểm tra trang Giới thiệu (/gioi-thieu): Banner 31 năm, #about-1, #about-2 & Timeline #about-3
- `TC-ABOUT-02` — *Giới thiệu (Cơ cấu & Thành tựu)*: Kiểm tra #about-4 Cơ cấu tổ chức (3 Tabs + XEM THÊM/RÚT GỌN) & #about-6 Thành tựu PDF
- `TC-POLICY-01` — *Chính sách*: Kiểm tra trang Chính sách (/chinh-sach) & tải PDF song ngữ Bảo vệ dữ liệu cá nhân
- `TC-NEWS-01` — *Tin tức - Sự kiện*: Kiểm tra 4 chuyên mục Tin tức - Sự kiện (/tin-tuc) & Phân trang (?pagenumber=)
- `TC-NEWS-02` — *Tin tức - Sự kiện (Chi tiết)*: Kiểm tra trang Chi tiết bài viết: Breadcrumb 3 cấp, Chia sẻ MXH, Tin liên quan & Console
- `TC-CONTACT-01` — *Liên hệ*: Kiểm tra trang Liên hệ (/lien-he): Thông tin trụ sở & tải 2 PDF Quy trình khách hàng
- `TC-CONTACT-02` — *Liên hệ (Form)*: Kiểm tra Validation & Security form Liên hệ (Họ và tên, SĐT, Email, Nội dung, CAPTCHA)
- `TC-RESP-01` — *Responsive Mobile (375x812)*: Kiểm tra giao diện Mobile 375x812: Ngăn kéo #mobileMenu, Tìm kiếm & Chống tràn ngang
- `TC-RESP-02` — *Responsive Tablet (768x1024)*: Kiểm tra giao diện Tablet 768x1024 cho Bảng, Form phức tạp & Các cổng phụ
- `TC-RESP-03` — *Cross-Browser & Console Audit*: Kiểm tra tương thích Chrome vs Edge & rà soát Console/Network trên 11 trang + 3 cổng phụ
- `TC-PERF-01` — *Hiệu năng tải trang (Slow 3G)*: Kiểm tra tải Trang chủ (8 slide ảnh), Sản phẩm PDF & Nhà đầu tư ở mạng chậm Slow 3G
- `TC-QA-01` — *HTTPS, Mixed Content & Sitemap*: Kiểm tra cấu hình HTTPS, link dùng http:// (Mixed Content) và trang sitemap.aspx

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
