# Thống Kê & Bóc Tách Chức Năng Website Bảo Long Từ A Đến Z (Phần → Chức Năng Lớn → Chức Năng Nhỏ)

- **Mục đích:** Bóc tách và thống kê đầy đủ **website chính [https://baolonginsurance.com.vn/](https://baolonginsurance.com.vn/)** (+ 3 cổng `tracuu`, `thanhtoan`, `bta`) xem có tổng cộng **bao nhiêu Phần (`11` Phần)**, mỗi Phần có **những Chức năng lớn nào (`18` Chức năng lớn)**, và trong từng Chức năng lớn gồm **bao nhiêu Chức năng nhỏ hơn (`68` mã CN gốc / tách thành `71` luồng kiểm thử độc lập)** để 5 thành viên kiểm thử đầy đủ đúng phần mình phụ trách từ A đến Z.
- **File Excel/CSV kèm theo:** [CHUC_NANG_WEBSITE_A_Z.csv](./CHUC_NANG_WEBSITE_A_Z.csv)
- **Google Sheet theo dõi 5 Tab:** `Dashboard & Tien do` | `Cay Chuc nang (5 Nguoi)` | `Chi tiet 68 Chuc nang` | `Theo doi Test (60 Cases)` | `Huong dan su dung`

## 1. Bảng thống kê số lượng Phần, Chức năng lớn & Chức năng nhỏ theo 5 thành viên

| Thành viên | Phạm vi phụ trách trên Website | Số Phần | Các Phần phụ trách | Số Chức năng lớn | Tổng Chức năng nhỏ hơn | Kế hoạch kiểm thử riêng |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| **TV1 - Đỗ Ngọc Phát** | Trưởng nhóm (Test Lead) — Khung chung, Tìm kiếm & Trang chủ | 2 | Phần 1: Khung Header, Điều hướng Toàn trang & Footer, Phần 2: Tìm kiếm Toàn cục & Trang chủ | 4 | **16** | [TV1_DoNgocPhat.md](./plans/TV1_DoNgocPhat.md) |
| **TV2 - Lâm Chí Vĩ** | Sản phẩm (Cá nhân/Doanh nghiệp/Môi trường mạng) & Cổng Bảo Tâm An | 2 | Phần 3: Hệ thống Sản phẩm Bảo hiểm, Phần 4: Cổng Mua Trực Tuyến Bảo Tâm An (bta) & Đối tác | 4 | **15** | [TV2_LamChiVi.md](./plans/TV2_LamChiVi.md) |
| **TV3 - Nguyễn Phan Minh Hiếu** | Bồi thường 5 nhóm & Cổng Tra cứu GCNBH / Thanh toán | 2 | Phần 5: Phân hệ Bồi thường, Phần 6: Cổng Tra cứu Thông tin & Cổng Thanh toán | 2 | **8** | [TV3_NguyenPhanMinhHieu.md](./plans/TV3_NguyenPhanMinhHieu.md) |
| **TV4 - Huỳnh Thị Kim Trang** | Mạng lưới, Tuyển dụng - Đại lý & Nhà đầu tư | 3 | Phần 7: Mạng lưới Chi nhánh Toàn quốc, Phần 8: Tuyển dụng - Đại lý, Phần 9: Quan hệ Nhà đầu tư | 4 | **15** *(tách 18 luồng)* | [TV4_HuynhThiKimTrang.md](./plans/TV4_HuynhThiKimTrang.md) |
| **TV5 - Nguyễn Thị Yến Nhi** | Giới thiệu, Chính sách, Tin tức, Liên hệ & Responsive / Hiệu năng | 2 | Phần 10: Giới thiệu Doanh nghiệp & Chính sách, Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng | 4 | **14** | [TV5_NguyenThiYenNhi.md](./plans/TV5_NguyenThiYenNhi.md) |
| **TỔNG WEBSITE BẢO LONG** | Website chính + 3 cổng (`tracuu`, `thanhtoan`, `bta`) | **11 Phần** | Từ Phần 1 đến Phần 11 | **18** | **68** *(71 luồng chi tiết)* | [TEST_PLAN.md](./TEST_PLAN.md) |

---

## 2. Tổng hợp nhanh 11 Phần & 18 Chức năng lớn (Mỗi phần gồm bao nhiêu chức năng nhỏ?)

| Mã Phần | Phần chức năng trên Website | Chức năng lớn | Số CN nhỏ hơn | Người phụ trách kiểm thử | Đường dẫn trên Website Bảo Long |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `P01` | Phần 1: Khung Header, Điều hướng Toàn trang & Footer | `L01` — 01. Header, Logo, Đa ngôn ngữ & Menu chính | **5** | TV1 - Đỗ Ngọc Phát | https://baolonginsurance.com.vn/ |
| `P01` | Phần 1: Khung Header, Điều hướng Toàn trang & Footer | `L02` — 02. Footer 4 cột, Pháp lý, 4 Nút nổi & Sitemap | **3** | TV1 - Đỗ Ngọc Phát | https://baolonginsurance.com.vn/ |
| `P02` | Phần 2: Tìm kiếm Toàn cục & Trang chủ | `L03` — 03. Hệ thống Tìm kiếm toàn cục (SearchResults.aspx) | **3** | TV1 - Đỗ Ngọc Phát | https://baolonginsurance.com.vn/ |
| `P02` | Phần 2: Tìm kiếm Toàn cục & Trang chủ | `L04` — 04. Trang chủ Bảo Long (5 khối nội dung + 4 Quick Links) | **5** | TV1 - Đỗ Ngọc Phát | https://baolonginsurance.com.vn/ |
| `P03` | Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L05` — 05. Sản phẩm Cá nhân (10 sản phẩm & Trang chi tiết) | **4** | TV2 - Lâm Chí Vĩ | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan |
| `P03` | Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L06` — 06. Sản phẩm Doanh nghiệp (6 nhóm ngành & Sản phẩm con) | **3** | TV2 - Lâm Chí Vĩ | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep |
| `P03` | Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L07` — 07. Sản phẩm Môi trường mạng & Công bố sản phẩm mới | **2** | TV2 - Lâm Chí Vĩ | https://baolonginsurance.com.vn/san-pham/san-pham-tren-moi-truong-mang |
| `P04` | Phần 4: Cổng Mua Trực Tuyến Bảo Tâm An (bta) & Đối tác | `L08` — 08. Cổng Bảo Tâm An (Gói quyền lợi, Mua 3 bước, Tính phí & Bồi thường) | **6** | TV2 - Lâm Chí Vĩ | https://bta.baolonginsurance.com.vn/ |
| `P05` | Phần 5: Phân hệ Bồi thường | `L09` — 09. Bồi thường 5 nhóm nghiệp vụ, Biểu mẫu & Yêu cầu bồi thường | **4** | TV3 - Nguyễn Phan Minh Hiếu | https://baolonginsurance.com.vn/boi-thuong |
| `P06` | Phần 6: Cổng Tra cứu Thông tin & Cổng Thanh toán | `L10` — 10. Cổng Tra cứu GCNBH (Xe/Người) & Cổng Thanh toán | **4** | TV3 - Nguyễn Phan Minh Hiếu | https://tracuu.baolonginsurance.com.vn/ |
| `P07` | Phần 7: Mạng lưới Chi nhánh Toàn quốc | `L11` — 11. Mạng lưới (Lọc 25 Tỉnh/Xã, Bản đồ & 46+ Đơn vị) | **3** | TV4 - Huỳnh Thị Kim Trang | https://baolonginsurance.com.vn/mang-luoi |
| `P08` | Phần 8: Tuyển dụng - Đại lý | `L12` — 12. Tuyển dụng (5 vị trí 2026, Lọc, Chi tiết & Upload CV < 1MB) | **4** *(tách 5 luồng)* | TV4 - Huỳnh Thị Kim Trang | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
| `P08` | Phần 8: Tuyển dụng - Đại lý | `L13` — 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã) | **3** *(tách 5 luồng)* | TV4 - Huỳnh Thị Kim Trang | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
| `P09` | Phần 9: Quan hệ Nhà đầu tư | `L14` — 14. Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF & Microsite BCTN) | **5** | TV4 - Huỳnh Thị Kim Trang | https://baolonginsurance.com.vn/nha-dau-tu |
| `P10` | Phần 10: Giới thiệu Doanh nghiệp & Chính sách | `L15` — 15. Trang Giới thiệu (5 phân đoạn #about-1..4, #about-6) | **4** | TV5 - Nguyễn Thị Yến Nhi | https://baolonginsurance.com.vn/gioi-thieu |
| `P10` | Phần 10: Giới thiệu Doanh nghiệp & Chính sách | `L16` — 16. Chính sách Bảo vệ & Xử lý Dữ liệu cá nhân | **2** | TV5 - Nguyễn Thị Yến Nhi | https://baolonginsurance.com.vn/chinh-sach |
| `P11` | Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng | `L17` — 17. Tin tức - Sự kiện (4 chuyên mục, Phân trang & Chi tiết) | **2** | TV5 - Nguyễn Thị Yến Nhi | https://baolonginsurance.com.vn/tin-tuc |
| `P11` | Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng | `L18` — 18. Liên hệ & Kiểm thử Responsive / Cross-Browser / Hiệu năng | **6** | TV5 - Nguyễn Thị Yến Nhi | https://baolonginsurance.com.vn/lien-he |

---

## 3. Cây chi tiết theo từng thành viên: Phần → Chức năng lớn → Chức năng nhỏ hơn

### TV1 - Đỗ Ngọc Phát — Trưởng nhóm (Test Lead) — Khung chung, Tìm kiếm & Trang chủ (2 Phần | 4 Chức năng lớn | 16 Chức năng nhỏ hơn)

#### Phần 1: Khung Header, Điều hướng Toàn trang & Footer *(Tổng: 2 Chức năng lớn, 8 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L01`]: 01. Header, Logo, Đa ngôn ngữ & Menu chính** — gồm **5 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-01` | Logo thương hiệu BAO LONG INSURANCE | Hiển thị logo góc trên trái ở mọi trang; kiểm tra liên kết click về Trang chủ và giao thức http:// hay https:// | https://baolonginsurance.com.vn/ |
  | `CN-02` | Nút Hotline 1900 545517 | Gắn đúng giao thức gọi nhanh tel:1900545517 trên thanh Header ở mọi trang con | https://baolonginsurance.com.vn/ |
  | `CN-03` | Bộ chọn ngôn ngữ VN <-> EN | Dropdown chuyển đổi sang /en-US/ và quay lại VN; kiểm tra các mục dịch, link bị gãy hoặc tin cũ trên bản tiếng Anh | https://baolonginsurance.com.vn/en-US/ |
  | `CN-04` | Thanh Menu chính (11 mục) & Menu con (18 submenu) | 11 mục chính + 18 mục con xổ xuống ở Sản phẩm (4), Bồi thường (5), Tuyển dụng - Đại lý (2), Tin tức (4), Cổng tra cứu (2), Chính sách (1 PDF) | https://baolonginsurance.com.vn/ |
  | `CN-05` | Thanh điều hướng Breadcrumb trên các trang con | Chuỗi Trang chủ > Cấp cha > Trang hiện tại giúp định vị và quay về cấp cha ở mọi trang nội dung | https://baolonginsurance.com.vn/gioi-thieu |

- **Chức năng lớn [`L02`]: 02. Footer 4 cột, Pháp lý, 4 Nút nổi & Sitemap** — gồm **3 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-06` | Footer 4 cột liên kết (Giới thiệu, Sản phẩm, Nhà đầu tư, Bồi thường) | Đếm đủ 4 cột đường dẫn ở chân trang; kiểm tra liên kết cột Nhà đầu tư có trỏ đúng #section-1..#section-5 hay bị đảo vị trí | https://baolonginsurance.com.vn/ |
  | `CN-07` | Thông tin pháp lý & Mạng xã hội dưới Footer | Địa chỉ 185 Điện Biên Phủ (`TP. Hồ Chí Minh`), ĐT `+84 028 3823 9219` (đối chiếu chuẩn quốc tế `+84 28 3823 9219`), Hotline `1900 545517` (`tel:`), Email (`mailto:`), Giấy phép 71GP/KDBH, Copyright (`2022` vs `2026`), không `/` thừa, link Facebook & YouTube | https://baolonginsurance.com.vn/ |
  | `CN-08` | 4 nút nổi góc dưới phải & Trang Sitemap | 4 nút nổi: Lên đầu trang (^), Điện thoại (tel:), Messenger, Zalo OA; cùng trang Sitemap (/sitemap.aspx) liệt kê cây đường dẫn | https://baolonginsurance.com.vn/sitemap.aspx |

#### Phần 2: Tìm kiếm Toàn cục & Trang chủ *(Tổng: 2 Chức năng lớn, 8 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L03`]: 03. Hệ thống Tìm kiếm toàn cục (SearchResults.aspx)** — gồm **3 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-09` | Ô nhập từ khóa Tìm kiếm trên Header & Mobile Drawer | Ô nhập text kèm nút kính lúp thực hiện gửi từ khóa sang SearchResults.aspx?q=... khi nhấn kính lúp hoặc Enter | https://baolonginsurance.com.vn/ |
  | `CN-10` | Trang kết quả Tìm kiếm & Tìm lại từ khóa | Hiển thị tổng số kết quả, thời gian tìm (giây), đoạn trích có bôi đậm từ khóa và ô tìm lại trực tiếp trên trang kết quả | https://baolonginsurance.com.vn/SearchResults.aspx?q=ô+tô |
  | `CN-11` | Phân trang kết quả & Kiểm tra ca biên / đầu vào đặc biệt | Phân trang ?q=...&p=2 và phản hồi khi để trống, toàn dấu cách, từ khóa không tồn tại hoặc ký tự HTML/Script | https://baolonginsurance.com.vn/SearchResults.aspx?q=ô+tô |

- **Chức năng lớn [`L04`]: 04. Trang chủ Bảo Long (5 khối nội dung + 4 Quick Links)** — gồm **5 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-12` | Khối Hero Banner Slider (8 slide hình ảnh) | 8 slide hình ảnh chuyển tự động, hai nút điều hướng < / > và độ rõ nét ảnh hiển thị | https://baolonginsurance.com.vn/ |
  | `CN-13` | Khối SẢN PHẨM NỔI BẬT (Carousel 9 sản phẩm) | 9 thẻ sản phẩm nổi bật kéo trượt ngang và liên kết mở đúng từng trang chi tiết sản phẩm | https://baolonginsurance.com.vn/ |
  | `CN-14` | Khối BẢO HIỂM THEO NHU CẦU (2 Tab Doanh nghiệp & Cá nhân) | Tab Sản phẩm doanh nghiệp (6 nhóm) & Tab Sản phẩm cá nhân (8 mục, gồm liên kết sang Bảo Tâm An); kiểm tra 2 icon tab | https://baolonginsurance.com.vn/ |
  | `CN-15` | Khối CHỨNG NHẬN - GIẢI THƯỞNG (lọc năm 2025 -> 2018) | Bộ chuyển đổi năm 2025..2018 cập nhật hình ảnh/danh hiệu giải thưởng theo năm và nút XEM THÊM dẫn về /gioi-thieu#about-6 | https://baolonginsurance.com.vn/ |
  | `CN-16` | Khối TIN TỨC - SỰ KIỆN & Thanh 4 Quick Action Links | 1 bài tin nổi bật + 4 tin phụ + nút Xem thêm (/tin-tuc) cùng 4 khối liên kết nhanh (Hotline, Đăng ký đại lý, Mạng lưới, Liên hệ) | https://baolonginsurance.com.vn/ |

### TV2 - Lâm Chí Vĩ — Sản phẩm (Cá nhân/Doanh nghiệp/Môi trường mạng) & Cổng Bảo Tâm An (2 Phần | 4 Chức năng lớn | 15 Chức năng nhỏ hơn)

#### Phần 3: Hệ thống Sản phẩm Bảo hiểm *(Tổng: 3 Chức năng lớn, 9 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L05`]: 05. Sản phẩm Cá nhân (10 sản phẩm & Trang chi tiết)** — gồm **4 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-17` | Trang danh mục Sản phẩm Cá nhân (10 sản phẩm) | Liệt kê 10 SP: Sức khỏe toàn diện/cao cấp, Xe máy, Ô tô, Nhà, Tai nạn, Du lịch, Bảo Tâm An, An ninh mạng, Tiêu dùng | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan |
  | `CN-18` | Trang chi tiết Bảo hiểm Xe ô tô | Sticky Nav 3 mục, Tab Chương trình bảo hiểm, tải 1 file DOCX + 2 file PDF quy tắc biểu phí, và 5 câu hỏi FAQ đóng/mở | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan/bao-hiem-xe-o-to |
  | `CN-19` | Trang chi tiết Bảo hiểm Sức khỏe toàn diện (Golden Health) | Sticky Nav 4 mục, tải Brochure PDF, 2 Tab (5 gói Bronze->Diamond + Thủ tục bồi thường), Chi phí tham khảo & 6 FAQ Accordion | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan/bao-hiem-suc-khoe-toan-dien |
  | `CN-20` | Các trang chi tiết SP Cá nhân còn lại (8 sản phẩm khác) | Xe hai bánh, Sức khỏe cao cấp, Nhà tư nhân, Tai nạn, Du lịch, An ninh mạng, Tín dụng tiêu dùng: kiểm tra nội dung, tài liệu PDF & FAQ | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan |

- **Chức năng lớn [`L06`]: 06. Sản phẩm Doanh nghiệp (6 nhóm ngành & Sản phẩm con)** — gồm **3 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-21` | Trang tổng quan Sản phẩm Doanh nghiệp (6 nhóm ngành) | 6 nhóm: Hàng hải, Kỹ thuật, Trách nhiệm, Tài sản, Nông nghiệp, Hàng hóa xuất nhập khẩu | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep |
  | `CN-22` | Trang danh sách sản phẩm con trong từng nhóm Doanh nghiệp | Ví dụ nhóm Tài sản: Cháy nổ bắt buộc, Trộm cướp, Tiền, Mọi rủi ro tài sản, Gián đoạn kinh doanh... | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep/bao-hiem-tai-san |
  | `CN-23` | Trang chi tiết Sản phẩm Doanh nghiệp & Carousel BẢO HIỂM KHÁC | Ví dụ Bảo hiểm Cháy nổ bắt buộc: 5 khối nội dung, tải PDF quy tắc & carousel sản phẩm khác (kiểm tra lỗi JS Console idjs) | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep/bao-hiem-tai-san/bao-hiem-chay-no-bat-buoc |

- **Chức năng lớn [`L07`]: 07. Sản phẩm Môi trường mạng & Công bố sản phẩm mới** — gồm **2 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-24` | Trang Sản phẩm trên môi trường mạng (Kênh đối tác online) | Danh sách các kênh mua bảo hiểm qua website, Shopee, Lazada, MoMo, Viettel Money, VNPT... | https://baolonginsurance.com.vn/san-pham/san-pham-tren-moi-truong-mang |
  | `CN-25` | Trang Công bố sản phẩm mới & Phân trang tài liệu PDF | Danh sách các thông báo/quy tắc sản phẩm mới, nút phân trang và đường dẫn mở/tải PDF | https://baolonginsurance.com.vn/san-pham/cong-bo-san-pham-moi |

#### Phần 4: Cổng Mua Trực Tuyến Bảo Tâm An (bta) & Đối tác *(Tổng: 1 Chức năng lớn, 6 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L08`]: 08. Cổng Bảo Tâm An (Gói quyền lợi, Mua 3 bước, Tính phí & Bồi thường)** — gồm **6 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-26` | Trang chủ BTA, Giới thiệu & Bảng các gói quyền lợi | 4 gói quyền lợi chính: Gói cơ bản 10, Cơ bản 25, Cơ bản 30, Gói tiêu chuẩn 25 và menu điều hướng cổng BTA | https://bta.baolonginsurance.com.vn/ |
  | `CN-27` | Luồng đăng ký mua 3 bước (/dang-ky-hop-dong) | Nhập Người mua bảo hiểm, Người được bảo hiểm (Ngày sinh, Giới tính, Mối quan hệ, CMND) & Checkbox điều khoản (dừng trước thanh toán thật) | https://bta.baolonginsurance.com.vn/dang-ky-hop-dong |
  | `CN-28` | Chức năng tự động tính phí bảo hiểm theo Quyền lợi x Chu kỳ | Thay đổi 4 mức Quyền lợi x 2 Chu kỳ (Tháng/Năm) và đối chiếu số tiền tổng phí cập nhật theo thời gian thực | https://bta.baolonginsurance.com.vn/dang-ky-hop-dong |
  | `CN-29` | Đăng nhập tài khoản & Tra cứu hợp đồng BTA | Kiểm tra trang quản lý đăng nhập (/quan-ly-dang-nhap.bhbl) và liên kết Tra cứu hợp đồng BTA xem có mở đúng hay bị redirect về / | https://bta.baolonginsurance.com.vn/quan-ly-dang-nhap.bhbl |
  | `CN-30` | Form Đề nghị bồi thường BTA & Tra cứu bồi thường BTA | Kiểm tra form thêm/xóa nhiều ảnh chứng từ tại /de-nghi-boi-thuong.bhbl và trang /tra-cuu-boi-thuong.bhbl | https://bta.baolonginsurance.com.vn/de-nghi-boi-thuong.bhbl |
  | `CN-31` | Liên kết MUA NGAY từ bài sản phẩm sang cổng đối tác (MoMo...) | Kiểm tra nút MUA NGAY trong bài Bảo hiểm xe máy trên MoMo dẫn sang trang đích hợp lệ | https://baolonginsurance.com.vn/tin-tuc/tin-noi-bat/bao-hiem-xe-may-bao-long-2026-mua-ngay-tren-momo |

### TV3 - Nguyễn Phan Minh Hiếu — Bồi thường 5 nhóm & Cổng Tra cứu GCNBH / Thanh toán (2 Phần | 2 Chức năng lớn | 8 Chức năng nhỏ hơn)

#### Phần 5: Phân hệ Bồi thường *(Tổng: 1 Chức năng lớn, 4 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L09`]: 09. Bồi thường 5 nhóm nghiệp vụ, Biểu mẫu & Yêu cầu bồi thường** — gồm **4 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-32` | Trang tổng quan Bồi thường liệt kê đủ 5 nhóm nghiệp vụ | 5 nhóm: Sức khỏe & Du lịch, Xe cơ giới, Hàng hóa, Tàu thuyền, Tài sản Kỹ thuật; kiểm tra 5 thẻ/menu dẫn đúng chi tiết | https://baolonginsurance.com.vn/boi-thuong |
  | `CN-33` | Trang chi tiết từng nhóm bồi thường (Quy trình 4 bước & HSBT) | Nội dung Quy trình 4 bước, Danh mục HSBT, Hotline 24/7 (`tel:1900545517`), ghi rõ `Áp dụng từ ngày 01/07/2026`, kiểm tra lỗi lặp tiêu đề `QUY TRÌNH BỒI THƯỜNG`, ký tự `/` thừa ở Footer, SĐT chuẩn `+84 28 3823 9219`, nhất quán `TP. Hồ Chí Minh`, Copyright `2026` & bản dịch `VN/EN` | https://baolonginsurance.com.vn/boi-thuong/boi-thuong-bao-hiem-suc-khoe-du-lich |
  | `CN-34` | Tải tài liệu PDF & Biểu mẫu Word (.docx) bồi thường | Tải 2 PDF (`Quy trình`, `HSBT`) & đủ 4 biểu mẫu Sức khỏe (`BM 01, 02, 03, 19/QT-CN-01`), kiểm tra link tải **`BM 04/QT-GĐBT-08`** trên Xe cơ giới, URL chuẩn không hậu tố `-1` (`/bao-hiem-xe-co-gioi-1`), không lỗi `404`/mã hóa font tiếng Việt | https://baolonginsurance.com.vn/boi-thuong/bao-hiem-xe-co-gioi-1 |
  | `CN-35` | Form Yêu cầu giải quyết bồi thường trực tuyến | Các trường: Họ tên, SĐT, Email, Tiêu đề, Nội dung, đính kèm ảnh/PDF (`IMP-01`), chống spam (`IMP-02`: Smart Verify / Turnstile / reCAPTCHA v3 & làm mới không mất dữ liệu); kiểm tra không lặp tiêu đề (`BUG-01`, `BUG-02`), không lộ sẵn validation messages trong DOM tĩnh (`BUG-05`) & gửi email không lỗi SMTP `500` | https://baolonginsurance.com.vn/boi-thuong |

#### Phần 6: Cổng Tra cứu Thông tin & Cổng Thanh toán *(Tổng: 1 Chức năng lớn, 4 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L10`]: 10. Cổng Tra cứu GCNBH (Xe/Người) & Cổng Thanh toán** — gồm **4 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-36` | Tra cứu Giấy chứng nhận bảo hiểm — Xe cơ giới | Cổng tracuu: Số GCNBH *, Tên chủ xe, Biển kiểm soát, Số khung, Số Máy; kiểm tra cảnh báo khi bỏ trống * | https://tracuu.baolonginsurance.com.vn/ |
  | `CN-37` | Tra cứu Giấy chứng nhận bảo hiểm — Con người | Chuyển loại Con người: ô nhập đổi sang Số GCNBH *, Tên NĐBH, Loại định danh (CMND/CCCD/Hộ chiếu), Số định danh | https://tracuu.baolonginsurance.com.vn/ |
  | `CN-38` | Tra cứu & Thanh toán hợp đồng (thanhtoan.baolonginsurance.com.vn) | Kiểm tra 2 trường bắt buộc Số hợp đồng * & Mã số tra cứu *; validate bỏ trống và thử mã không tồn tại | https://thanhtoan.baolonginsurance.com.vn/ |
  | `CN-39` | Kiểm tra an toàn đầu vào & xử lý mã không hợp lệ trên 2 cổng tra cứu | Thử chuỗi XSS/SQLi & mã sai định dạng ở Số GCNBH / Số hợp đồng xác nhận thông báo an toàn, không văng lỗi 500 | https://tracuu.baolonginsurance.com.vn/ |

### TV4 - Huỳnh Thị Kim Trang — Mạng lưới, Tuyển dụng - Đại lý & Nhà đầu tư (3 Phần | 4 Chức năng lớn | 15 Chức năng nhỏ hơn)

#### Phần 7: Mạng lưới Chi nhánh Toàn quốc *(Tổng: 1 Chức năng lớn, 3 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L11`]: 11. Mạng lưới (Lọc 25 Tỉnh/Xã, Bản đồ & 46+ Đơn vị)** — gồm **3 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-40` | Bộ lọc liên động 2 cấp Tỉnh/Thành phố (25 tỉnh) -> Xã/Phường | Chọn Tỉnh -> dropdown Xã/Phường tự cập nhật tương ứng, bấm Tìm kiếm kiểm tra kết quả khớp và ca 0 kết quả | https://baolonginsurance.com.vn/mang-luoi |
  | `CN-41` | Bản đồ Google Maps tương tác & Chỉ đường | Kiểm tra hiển thị bản đồ, marker chi nhánh, phóng to/thu nhỏ, chuyển chế độ Vệ tinh & ghi nhận lỗi Console/Network nếu có | https://baolonginsurance.com.vn/mang-luoi |
  | `CN-42` | Danh sách Trụ sở chính & 46+ đơn vị thành viên | Kiểm tra địa chỉ (185 Điện Biên Phủ), SĐT, Hotline trên danh sách mạng lưới và độ khớp với Footer / Liên hệ | https://baolonginsurance.com.vn/mang-luoi |

#### Phần 8: Tuyển dụng - Đại lý *(Tổng: 2 Chức năng lớn, 7 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L12`]: 12. Tuyển dụng (5 vị trí 2026, Lọc, Chi tiết & Upload CV < 1MB)** — gồm **4 mã CN gốc (tách 5 luồng kiểm thử)**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-43` | Bộ lọc Tuyển dụng (Khu vực, Năm) & Bảng 5 vị trí đang mở | 2 dropdown Khu vực/Năm + nút TÌM KIẾM và bảng danh sách 5 vị trí tuyển dụng (01–05) kèm hạn nộp hồ sơ 31/12/2026 | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
  | `CN-44` | Mở rộng chi tiết tin Tuyển dụng | Click vào dòng vị trí mở accordion xem Điều kiện tuyển dụng, Mô tả công việc, Đơn vị & Email nhận hồ sơ b.ns@baohiembaolong.vn | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
  | `CN-45` | Form Nộp hồ sơ ứng tuyển qua iframe nội tuyến (JobApplyDialog.aspx) | Mở dòng vị trí xổ accordion chứa sẵn iframe JobApplyDialog.aspx (Desktop không có nút ỨNG TUYỂN); kiểm tra các trường Họ tên/SĐT/Email/Nội dung, Checkbox Chính sách bảo mật, CAPTCHA, nút GỬI & lỗi JS TypeError | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
  | `CN-46a` | Upload CV đính kèm (.rar/.zip/.doc/.docx/.pdf, < 1MB) | Kiểm tra tại ô File đính kèm 1 trong iframe JobApplyDialog.aspx: từ chối file sai định dạng (.exe/.png/.jpg), từ chối file >= 1MB, chấp nhận PDF < 1MB (không bấm gửi thật) | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |
  | `CN-46b` | Carousel Tin tức nhân sự & Khối Chính sách nhân sự | Kiểm tra carousel Tin tức nhân sự (6 bài Swiper, nút Next/Prev) và nội dung Chính sách nhân sự cuối trang | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/tuyen-dung |

- **Chức năng lớn [`L13`]: 13. Kênh Đại lý (Sticky Nav, 3 FAQ & Form Đăng ký 34 Tỉnh/Xã)** — gồm **3 mã CN gốc (tách 5 luồng kiểm thử)**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-47a` | Trang Đại lý: Sticky Nav 5 mục (#section-1..#section-5), Quyền lợi & E-learning | Bấm 5 liên kết Sticky Nav (#section-1..#section-5) xác nhận cuộn đúng vùng: Đại lý của Bảo Long, Quyền lợi hoa hồng, Huấn luyện / E-learning, FAQ & Đăng ký | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
  | `CN-47b` | Trang Đại lý: 3 FAQ Accordion đóng/mở | Đóng/mở lần lượt cả 3 câu hỏi thường gặp trong #section-4 (lưu ý chính tả câu 1) | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
  | `CN-48` | Form Đăng ký làm đại lý: Bộ lọc 34 Tỉnh/Thành -> Phường/Xã | Kiểm tra danh sách 34 Tỉnh/Thành ở mục Đại lý và chọn Tỉnh -> Phường/Xã cập nhật động | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
  | `CN-49a` | Form Đăng ký làm đại lý: SĐT, Email, CMND/CCCD, Datepicker Ngày cấp, Giới tính & Mục đích | Kiểm tra validate SĐT, Email, Số CMND/CCCD; lịch Telerik Ngày cấp, Giới tính radio (Nam/Nữ/Không xác định), Nơi cấp & Mục đích tham gia | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |
  | `CN-49b` | Form Đăng ký làm đại lý: CAPTCHA & Rà soát cuối form (không có checkbox điều khoản) | Kiểm tra CAPTCHA, nút GỬI và xác nhận thực tế cuối form hiện KHÔNG có checkbox điều khoản/chính sách dữ liệu cá nhân | https://baolonginsurance.com.vn/tuyen-dung-dai-ly/dai-ly |

#### Phần 9: Quan hệ Nhà đầu tư *(Tổng: 1 Chức năng lớn, 5 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L14`]: 14. Nhà đầu tư (5 chuyên mục, Lọc Năm, PDF & Microsite BCTN)** — gồm **5 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-50` | 5 chuyên mục Nhà đầu tư (#section-1 đến #section-5) | #section-1 Báo cáo TC, #section-2 BCTN, #section-3 Thông tin cổ đông, #section-4 Quản trị rủi ro, #section-5 Điều lệ | https://baolonginsurance.com.vn/nha-dau-tu |
  | `CN-51` | Bộ lọc động theo Năm từng mục (BCTC 2026->2015, BCTN 2025->2017, Cổ đông 2026->2020, QTRR 2026->2023, Tất cả) | Chọn từng Năm trong dropdown 5 chuyên mục (ví dụ BCTC 2026->2015 / mẫu 2025->Tất cả) để xác nhận danh sách báo cáo cập nhật đúng theo năm | https://baolonginsurance.com.vn/nha-dau-tu |
  | `CN-52` | Tải file PDF Báo cáo tài chính, Quản trị rủi ro & Điều lệ lần 14 | Mở/tải các tệp PDF kiểm tra tình trạng HTTP 200, nội dung hiển thị đúng tiêu đề | https://baolonginsurance.com.vn/nha-dau-tu |
  | `CN-53` | Báo cáo thường niên (bctn20xx) & Rà soát link mẫu giả (Thông tin cổ đông / BCTC) | Kiểm tra các link BCTN 2022–2025 (bctn20xx) & 2017–2021 (PDF), phát hiện link tài liệu giả file-examples.com (Cổ đông 2020–2022) & africau.edu (BCTC Quý I/2022) | https://baolonginsurance.com.vn/nha-dau-tu |
  | `CN-54` | Khớp 5 liên kết cột Nhà đầu tư dưới Footer tới đúng #section-1..#section-5 | Kiểm tra link Quản trị rủi ro và Điều lệ ở Footer có đang bị tráo #section-4/#section-5 không | https://baolonginsurance.com.vn/nha-dau-tu |

### TV5 - Nguyễn Thị Yến Nhi — Giới thiệu, Chính sách, Tin tức, Liên hệ & Responsive / Hiệu năng (2 Phần | 4 Chức năng lớn | 14 Chức năng nhỏ hơn)

#### Phần 10: Giới thiệu Doanh nghiệp & Chính sách *(Tổng: 2 Chức năng lớn, 6 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L15`]: 15. Trang Giới thiệu (5 phân đoạn #about-1..4, #about-6)** — gồm **4 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-55` | Banner 31 năm, #about-1 Giới thiệu chung & #about-2 Tầm nhìn - Sứ mệnh - Giá trị | Kiểm tra hiển thị hình ảnh banner 31 năm, nội dung giới thiệu chung và 3 thẻ giá trị cốt lõi | https://baolonginsurance.com.vn/gioi-thieu |
  | `CN-56` | #about-3 Timeline lịch sử hình thành (15 mốc từ 1995 -> 2025) | Kiểm tra đủ 15 mốc lịch sử 1995–2025 kèm hình ảnh minh họa, bố cục không bị đè chữ | https://baolonginsurance.com.vn/gioi-thieu |
  | `CN-57` | #about-4 Cơ cấu tổ chức (3 Tab & nút XEM THÊM / RÚT GỌN) | Chuyển đổi 3 Tab (HĐQT, Ban kiểm soát, Ban Tổng Giám đốc) và bấm XEM THÊM / RÚT GỌN tiểu sử lãnh đạo | https://baolonginsurance.com.vn/gioi-thieu |
  | `CN-58` | #about-6 Thành tựu đạt được & Tải PDF giải thưởng | Kiểm tra mục thành tựu, bấm tải file PDF giải thưởng tiêu biểu xác nhận mở được không 404 | https://baolonginsurance.com.vn/gioi-thieu |

- **Chức năng lớn [`L16`]: 16. Chính sách Bảo vệ & Xử lý Dữ liệu cá nhân** — gồm **2 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-59` | Hiển thị & Tải file PDF song ngữ Chính sách dữ liệu cá nhân | Mở /chinh-sach kiểm tra PDF Chính sách bảo vệ và xử lý dữ liệu cá nhân song ngữ VN/EN | https://baolonginsurance.com.vn/chinh-sach |
  | `CN-60` | Liên kết Chính sách từ Menu chính, Footer và Checkbox ở các Form | Kiểm tra mọi liên kết dẫn tới trang Chính sách đều mở đúng tệp PDF mới nhất, có mở tab mới khi đang nhập form | https://baolonginsurance.com.vn/chinh-sach |

#### Phần 11: Tin tức, Liên hệ & Responsive / Cross-Browser / Hiệu năng *(Tổng: 2 Chức năng lớn, 8 Chức năng nhỏ hơn)*

- **Chức năng lớn [`L17`]: 17. Tin tức - Sự kiện (4 chuyên mục, Phân trang & Chi tiết)** — gồm **2 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-61` | 4 chuyên mục Tin tức & Phân trang số (?pagenumber=...) | Chuyển qua lại 4 mục (Tin nổi bật, Hoạt động, Công ty, Cổ đông) và bấm trang 1, 2, 3... kiểm tra đổi bài viết | https://baolonginsurance.com.vn/tin-tuc |
  | `CN-62` | Trang chi tiết bài viết (Breadcrumb, Chia sẻ MXH, 5 Tin liên quan) | Kiểm tra Breadcrumb 3 cấp, tiêu đề H1, ngày đăng, nút chia sẻ Facebook/Pinterest/Twitter, 5 tin liên quan & Console idjs | https://baolonginsurance.com.vn/tin-tuc |

- **Chức năng lớn [`L18`]: 18. Liên hệ & Kiểm thử Responsive / Cross-Browser / Hiệu năng** — gồm **6 chức năng nhỏ hơn**:

  | Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
  | :---: | :--- | :--- | :--- |
  | `CN-63` | Trang Liên hệ: Thông tin trụ sở & Tải 2 PDF Quy trình khách hàng | Địa chỉ 185 Điện Biên Phủ (`TP. Hồ Chí Minh`), Hotline `1900 545517` (`tel:`), Email `info@baohiembaolong.vn` (`mailto:`), ĐT chuẩn quốc tế `+84 28 3823 9219` (web gốc `+84 02838239219`) và tải 2 PDF quy trình | https://baolonginsurance.com.vn/lien-he |
  | `CN-64` | Form Liên hệ trực tuyến (Validate & Bảo mật đầu vào) | Kiểm tra Họ tên, SĐT, Email, Nội dung, CAPTCHA khi bỏ trống, nhập sai Email/SĐT, chuỗi HTML/XSS (không spam gửi thật) | https://baolonginsurance.com.vn/lien-he |
  | `CN-65` | Giao diện Mobile (375x812) & Ngăn kéo #mobileMenu | Kiểm tra nút menu 3 gạch mở #mobileMenu (ô tìm kiếm + 11 menu), không bị tràn ngang và 4 nút nổi không che mất nút form | https://baolonginsurance.com.vn/ |
  | `CN-66` | Giao diện Tablet (768x1024) trên các bảng & cổng phụ | Kiểm tra bảng quyền lợi, bảng tuyển dụng, form đại lý, bản đồ Mạng lưới và 3 cổng phụ hiển thị gọn không vỡ khung | https://baolonginsurance.com.vn/ |
  | `CN-67` | Tương thích Chrome vs Edge & Rà soát JS Console / Network 404/401 | So sánh hiển thị giữa Chrome và Edge; thống kê các lỗi Console (idjs, TypeError) và tài nguyên 401/404 thực tế trên site | https://baolonginsurance.com.vn/ |
  | `CN-68` | Hiệu năng tải trang (Slow 3G) & Chuẩn HTTPS / Mixed Content | Kiểm tra thời gian tải Trang chủ / Sản phẩm trên Slow 3G và tìm các link dùng http:// (Mixed Content) còn sót | https://baolonginsurance.com.vn/ |
