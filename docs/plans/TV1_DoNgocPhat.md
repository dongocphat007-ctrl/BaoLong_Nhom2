# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV1: **Đỗ Ngọc Phát**

- **Thành viên:** `TV1` — **Đỗ Ngọc Phát** | **Vai trò:** Trưởng nhóm (Test Lead) — Khung dùng chung, Tìm kiếm & Trang chủ
- **Khối lượng kiểm thử trên Website Bảo Long:** **2 Phần** | **4 Chức năng lớn** | **16 Chức năng nhỏ hơn**
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/ & https://baolonginsurance.com.vn/en-US/
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 1: Khung Header, Điều hướng Toàn trang & Footer | `L01` — 01. Header, Logo, Đa ngôn ngữ & Menu chính | **5** | `CN-01, CN-02, CN-03, CN-04, CN-05` |
| Phần 1: Khung Header, Điều hướng Toàn trang & Footer | `L02` — 02. Footer 4 cột, Pháp lý, 4 Nút nổi & Sitemap | **3** | `CN-06, CN-07, CN-08` |
| Phần 2: Tìm kiếm Toàn cục & Trang chủ | `L03` — 03. Hệ thống Tìm kiếm toàn cục (SearchResults.aspx) | **3** | `CN-09, CN-10, CN-11` |
| Phần 2: Tìm kiếm Toàn cục & Trang chủ | `L04` — 04. Trang chủ Bảo Long (5 khối nội dung + 4 Quick Links) | **5** | `CN-12, CN-13, CN-14, CN-15, CN-16` |

---

## 2. Chi tiết từng Phần, Chức năng lớn & Từng Chức năng nhỏ hơn cần kiểm thử

### Phần 1: Khung Header, Điều hướng Toàn trang & Footer *(Gồm: 2 Chức năng lớn · 8 Chức năng nhỏ hơn)*

#### Chức năng lớn `L01`: 01. Header, Logo, Đa ngôn ngữ & Menu chính *(gồm **5** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-01` | Logo thương hiệu BAO LONG INSURANCE | Hiển thị logo góc trên trái ở mọi trang; kiểm tra liên kết click về Trang chủ và giao thức http:// hay https:// | https://baolonginsurance.com.vn/ |
| `CN-02` | Nút Hotline 1900 545517 | Gắn đúng giao thức gọi nhanh tel:1900545517 trên thanh Header ở mọi trang con | https://baolonginsurance.com.vn/ |
| `CN-03` | Bộ chọn ngôn ngữ VN <-> EN | Dropdown chuyển đổi sang /en-US/ và quay lại VN; kiểm tra các mục dịch, link bị gãy hoặc tin cũ trên bản tiếng Anh | https://baolonginsurance.com.vn/en-US/ |
| `CN-04` | Thanh Menu chính (11 mục) & Menu con (18 submenu) | 11 mục chính + 18 mục con xổ xuống ở Sản phẩm (4), Bồi thường (5), Tuyển dụng - Đại lý (2), Tin tức (4), Cổng tra cứu (2), Chính sách (1 PDF) | https://baolonginsurance.com.vn/ |
| `CN-05` | Thanh điều hướng Breadcrumb trên các trang con | Chuỗi Trang chủ > Cấp cha > Trang hiện tại giúp định vị và quay về cấp cha ở mọi trang nội dung | https://baolonginsurance.com.vn/gioi-thieu |

#### Chức năng lớn `L02`: 02. Footer 4 cột, Pháp lý, 4 Nút nổi & Sitemap *(gồm **3** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-06` | Footer 4 cột liên kết (Giới thiệu, Sản phẩm, Nhà đầu tư, Bồi thường) | Đếm đủ 4 cột đường dẫn ở chân trang; kiểm tra liên kết cột Nhà đầu tư có trỏ đúng #section-1..#section-5 hay bị đảo vị trí | https://baolonginsurance.com.vn/ |
| `CN-07` | Thông tin pháp lý & Mạng xã hội dưới Footer | Địa chỉ 185 Điện Biên Phủ (`TP. Hồ Chí Minh`), ĐT `+84 028 3823 9219` (đối chiếu chuẩn quốc tế `+84 28 3823 9219`), Hotline `1900 545517` (`tel:`), Email (`mailto:`), Giấy phép `71GP/KDBH`, Copyright (`2022` vs `2026`), không ký tự `/` thừa, link Facebook & YouTube | https://baolonginsurance.com.vn/ |
| `CN-08` | 4 nút nổi góc dưới phải & Trang Sitemap | 4 nút nổi: Lên đầu trang (^), Điện thoại (tel:), Messenger, Zalo OA; cùng trang Sitemap (/sitemap.aspx) liệt kê cây đường dẫn | https://baolonginsurance.com.vn/sitemap.aspx |

### Phần 2: Tìm kiếm Toàn cục & Trang chủ *(Gồm: 2 Chức năng lớn · 8 Chức năng nhỏ hơn)*

#### Chức năng lớn `L03`: 03. Hệ thống Tìm kiếm toàn cục (SearchResults.aspx) *(gồm **3** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-09` | Ô nhập từ khóa Tìm kiếm trên Header & Mobile Drawer | Ô nhập text kèm nút kính lúp thực hiện gửi từ khóa sang SearchResults.aspx?q=... khi nhấn kính lúp hoặc Enter | https://baolonginsurance.com.vn/ |
| `CN-10` | Trang kết quả Tìm kiếm & Tìm lại từ khóa | Hiển thị tổng số kết quả, thời gian tìm (giây), đoạn trích có bôi đậm từ khóa và ô tìm lại trực tiếp trên trang kết quả | https://baolonginsurance.com.vn/SearchResults.aspx?q=ô+tô |
| `CN-11` | Phân trang kết quả & Kiểm tra ca biên / đầu vào đặc biệt | Phân trang ?q=...&p=2 và phản hồi khi để trống, toàn dấu cách, từ khóa không tồn tại hoặc ký tự HTML/Script | https://baolonginsurance.com.vn/SearchResults.aspx?q=ô+tô |

#### Chức năng lớn `L04`: 04. Trang chủ Bảo Long (5 khối nội dung + 4 Quick Links) *(gồm **5** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-12` | Khối Hero Banner Slider (8 slide hình ảnh) | 8 slide hình ảnh chuyển tự động, hai nút điều hướng < / > và độ rõ nét ảnh hiển thị | https://baolonginsurance.com.vn/ |
| `CN-13` | Khối SẢN PHẨM NỔI BẬT (Carousel 9 sản phẩm) | 9 thẻ sản phẩm nổi bật kéo trượt ngang và liên kết mở đúng từng trang chi tiết sản phẩm | https://baolonginsurance.com.vn/ |
| `CN-14` | Khối BẢO HIỂM THEO NHU CẦU (2 Tab Doanh nghiệp & Cá nhân) | Tab Sản phẩm doanh nghiệp (6 nhóm) & Tab Sản phẩm cá nhân (8 mục, gồm liên kết sang Bảo Tâm An); kiểm tra 2 icon tab | https://baolonginsurance.com.vn/ |
| `CN-15` | Khối CHỨNG NHẬN - GIẢI THƯỞNG (lọc năm 2025 -> 2018) | Bộ chuyển đổi năm 2025..2018 cập nhật hình ảnh/danh hiệu giải thưởng theo năm và nút XEM THÊM dẫn về /gioi-thieu#about-6 | https://baolonginsurance.com.vn/ |
| `CN-16` | Khối TIN TỨC - SỰ KIỆN & Thanh 4 Quick Action Links | 1 bài tin nổi bật + 4 tin phụ + nút Xem thêm (/tin-tuc) cùng 4 khối liên kết nhanh (Hotline, Đăng ký đại lý, Mạng lưới, Liên hệ) | https://baolonginsurance.com.vn/ |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Mở Desktop (`1440x900`), bật DevTools (`F12` -> `Console` + `Network`) và điều phối cả nhóm thống nhất quy tắc không gửi đơn rác/thanh toán thật trên website đang chạy.
2. Rà soát **Phần 1** (`L01` gồm `5` CN nhỏ, `L02` gồm `3` CN nhỏ): đếm đủ 11 mục menu chính + 18 menu con xổ xuống, kiểm tra Logo (http vs https), nút Hotline `tel:1900545517`, chuyển ngữ `VN <-> EN` (`/en-US/`), Breadcrumb trang con, Footer 4 cột (đặc biệt anchor cột Nhà đầu tư `#section-4`/`#section-5`), 4 nút nổi & Sitemap.
3. Rà soát **Phần 2** (`L03` gồm `3` CN nhỏ, `L04` gồm `5` CN nhỏ): kiểm tra Tìm kiếm toàn cục (`SearchResults.aspx?q=...`), đếm tổng kết quả, phân trang, xử lý rỗng/không tồn tại/`XSS`; sau đó rà đủ 5 khối Trang chủ (8 Hero Banner, 9 SP Nổi bật, 2 Tab Theo nhu cầu Doanh nghiệp/Cá nhân và 2 icon tab, Giải thưởng 2025->2018, Tin tức + 4 Quick Links).
4. Kiểm thử xong chức năng nào thì mở Google Sheet **Tab 3 (`Chi tiet 68 Chuc nang`)** tick ☑ & chọn trạng thái (`Hoạt động đúng (Pass)` / `Có lỗi (Fail)`), rồi tick tổng hợp Chức năng lớn tại **Tab 2 (`Cay Chuc nang (5 Nguoi)`)**.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV1`

- `TC-UI-01` — *Header & Logo*: Kiểm tra hiển thị Logo BAO LONG INSURANCE và giao thức URL trang chủ
- `TC-UI-02` — *Header & Menu (11 mục)*: Kiểm tra đủ 11 mục menu chính và toàn bộ menu con xổ xuống
- `TC-UI-03` — *Header & Breadcrumb*: Kiểm tra nút Hotline 1900 545517 và Breadcrumb trên các trang con
- `TC-UI-04` — *Header & Đa ngôn ngữ*: Kiểm tra chuyển đổi ngôn ngữ VN <-> EN (/en-US/) và rà soát link hỏng bản EN
- `TC-UI-05` — *Tìm kiếm toàn cục*: Tìm kiếm toàn cục với từ khóa hợp lệ trên SearchResults.aspx và phân trang
- `TC-UI-06` — *Tìm kiếm toàn cục*: Tìm kiếm với chuỗi rỗng, khoảng trắng, từ khóa không tồn tại & XSS/SQLi
- `TC-UI-07` — *Tiện ích nổi (Floating Widgets)*: Kiểm tra 4 nút nổi góc dưới phải (Back-to-top, Hotline, Messenger, Zalo OA)
- `TC-UI-08` — *Footer*: Kiểm tra Footer (Thông tin công ty, Giấy phép, MXH & 4 cột liên kết)
- `TC-HOME-01` — *Trang chủ (Banner)*: Kiểm tra Hero Banner Slider (8 slide ảnh & nút điều hướng < / >)
- `TC-HOME-02` — *Trang chủ (Sản phẩm nổi bật)*: Kiểm tra khối SẢN PHẨM NỔI BẬT (Swiper carousel 9 sản phẩm)
- `TC-HOME-03` — *Trang chủ (Bảo hiểm theo nhu cầu)*: Kiểm tra chuyển Tab 'Sản phẩm doanh nghiệp' (6 nhóm) & 'Sản phẩm cá nhân' (8 SP)
- `TC-HOME-04` — *Trang chủ (Giải thưởng, Tin tức & Quick Bar)*: Kiểm tra khối CHỨNG NHẬN - GIẢI THƯỞNG (2025-2018), TIN TỨC - SỰ KIỆN & 4 khối Quick Link

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
