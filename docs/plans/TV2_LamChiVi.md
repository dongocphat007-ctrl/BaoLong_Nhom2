# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV2: **Lâm Chí Vĩ**

- **Thành viên:** `TV2` — **Lâm Chí Vĩ** | **Vai trò:** Kiểm thử Hệ thống Sản phẩm & Cổng Bảo Tâm An
- **Khối lượng kiểm thử trên Website Bảo Long:** **2 Phần** | **4 Chức năng lớn** | **15 Chức năng nhỏ hơn**
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan & https://bta.baolonginsurance.com.vn/
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L05` — 05. Sản phẩm Cá nhân (10 sản phẩm & Trang chi tiết) | **4** | `CN-17, CN-18, CN-19, CN-20` |
| Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L06` — 06. Sản phẩm Doanh nghiệp (6 nhóm ngành & Sản phẩm con) | **3** | `CN-21, CN-22, CN-23` |
| Phần 3: Hệ thống Sản phẩm Bảo hiểm | `L07` — 07. Sản phẩm Môi trường mạng & Công bố sản phẩm mới | **2** | `CN-24, CN-25` |
| Phần 4: Cổng Mua Trực Tuyến Bảo Tâm An (bta) & Đối tác | `L08` — 08. Cổng Bảo Tâm An (Gói quyền lợi, Mua 3 bước, Tính phí & Bồi thường) | **6** | `CN-26, CN-27, CN-28, CN-29, CN-30, CN-31` |

---

## 2. Chi tiết từng Phần, Chức năng lớn & Từng Chức năng nhỏ hơn cần kiểm thử

### Phần 3: Hệ thống Sản phẩm Bảo hiểm *(Gồm: 3 Chức năng lớn · 9 Chức năng nhỏ hơn)*

#### Chức năng lớn `L05`: 05. Sản phẩm Cá nhân (10 sản phẩm & Trang chi tiết) *(gồm **4** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-17` | Trang danh mục Sản phẩm Cá nhân (10 sản phẩm) | Liệt kê 10 SP: Sức khỏe toàn diện/cao cấp, Xe máy, Ô tô, Nhà, Tai nạn, Du lịch, Bảo Tâm An, An ninh mạng, Tiêu dùng | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan |
| `CN-18` | Trang chi tiết Bảo hiểm Xe ô tô | Sticky Nav 3 mục, Tab Chương trình bảo hiểm, tải 1 file DOCX + 2 file PDF quy tắc biểu phí, và 5 câu hỏi FAQ đóng/mở | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan/bao-hiem-xe-o-to |
| `CN-19` | Trang chi tiết Bảo hiểm Sức khỏe toàn diện (Golden Health) | Sticky Nav 4 mục, tải Brochure PDF, 2 Tab (5 gói Bronze->Diamond + Thủ tục bồi thường), Chi phí tham khảo & 6 FAQ Accordion | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan/bao-hiem-suc-khoe-toan-dien |
| `CN-20` | Các trang chi tiết SP Cá nhân còn lại (8 sản phẩm khác) | Xe hai bánh, Sức khỏe cao cấp, Nhà tư nhân, Tai nạn, Du lịch, An ninh mạng, Tín dụng tiêu dùng: kiểm tra nội dung, tài liệu PDF & FAQ | https://baolonginsurance.com.vn/san-pham/san-pham-ca-nhan |

#### Chức năng lớn `L06`: 06. Sản phẩm Doanh nghiệp (6 nhóm ngành & Sản phẩm con) *(gồm **3** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-21` | Trang tổng quan Sản phẩm Doanh nghiệp (6 nhóm ngành) | 6 nhóm: Hàng hải, Kỹ thuật, Trách nhiệm, Tài sản, Nông nghiệp, Hàng hóa xuất nhập khẩu | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep |
| `CN-22` | Trang danh sách sản phẩm con trong từng nhóm Doanh nghiệp | Ví dụ nhóm Tài sản: Cháy nổ bắt buộc, Trộm cướp, Tiền, Mọi rủi ro tài sản, Gián đoạn kinh doanh... | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep/bao-hiem-tai-san |
| `CN-23` | Trang chi tiết Sản phẩm Doanh nghiệp & Carousel BẢO HIỂM KHÁC | Ví dụ Bảo hiểm Cháy nổ bắt buộc: 5 khối nội dung, tải PDF quy tắc & carousel sản phẩm khác (kiểm tra lỗi JS Console idjs) | https://baolonginsurance.com.vn/san-pham/san-pham-doanh-nghiep/bao-hiem-tai-san/bao-hiem-chay-no-bat-buoc |

#### Chức năng lớn `L07`: 07. Sản phẩm Môi trường mạng & Công bố sản phẩm mới *(gồm **2** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-24` | Trang Sản phẩm trên môi trường mạng (Kênh đối tác online) | Danh sách các kênh mua bảo hiểm qua website, Shopee, Lazada, MoMo, Viettel Money, VNPT... | https://baolonginsurance.com.vn/san-pham/san-pham-tren-moi-truong-mang |
| `CN-25` | Trang Công bố sản phẩm mới & Phân trang tài liệu PDF | Danh sách các thông báo/quy tắc sản phẩm mới, nút phân trang và đường dẫn mở/tải PDF | https://baolonginsurance.com.vn/san-pham/cong-bo-san-pham-moi |

### Phần 4: Cổng Mua Trực Tuyến Bảo Tâm An (bta) & Đối tác *(Gồm: 1 Chức năng lớn · 6 Chức năng nhỏ hơn)*

#### Chức năng lớn `L08`: 08. Cổng Bảo Tâm An (Gói quyền lợi, Mua 3 bước, Tính phí & Bồi thường) *(gồm **6** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-26` | Trang chủ BTA, Giới thiệu & Bảng các gói quyền lợi | 4 gói quyền lợi chính: Gói cơ bản 10, Cơ bản 25, Cơ bản 30, Gói tiêu chuẩn 25 và menu điều hướng cổng BTA | https://bta.baolonginsurance.com.vn/ |
| `CN-27` | Luồng đăng ký mua 3 bước (/dang-ky-hop-dong) | Nhập Người mua bảo hiểm, Người được bảo hiểm (Ngày sinh, Giới tính, Mối quan hệ, CMND) & Checkbox điều khoản (dừng trước thanh toán thật) | https://bta.baolonginsurance.com.vn/dang-ky-hop-dong |
| `CN-28` | Chức năng tự động tính phí bảo hiểm theo Quyền lợi x Chu kỳ | Thay đổi 4 mức Quyền lợi x 2 Chu kỳ (Tháng/Năm) và đối chiếu số tiền tổng phí cập nhật theo thời gian thực | https://bta.baolonginsurance.com.vn/dang-ky-hop-dong |
| `CN-29` | Đăng nhập tài khoản & Tra cứu hợp đồng BTA | Kiểm tra trang quản lý đăng nhập (/quan-ly-dang-nhap.bhbl) và liên kết Tra cứu hợp đồng BTA xem có mở đúng hay bị redirect về / | https://bta.baolonginsurance.com.vn/quan-ly-dang-nhap.bhbl |
| `CN-30` | Form Đề nghị bồi thường BTA & Tra cứu bồi thường BTA | Kiểm tra form thêm/xóa nhiều ảnh chứng từ tại /de-nghi-boi-thuong.bhbl và trang /tra-cuu-boi-thuong.bhbl | https://bta.baolonginsurance.com.vn/de-nghi-boi-thuong.bhbl |
| `CN-31` | Liên kết MUA NGAY từ bài sản phẩm sang cổng đối tác (MoMo...) | Kiểm tra nút MUA NGAY trong bài Bảo hiểm xe máy trên MoMo dẫn sang trang đích hợp lệ | https://baolonginsurance.com.vn/tin-tuc/tin-noi-bat/bao-hiem-xe-may-bao-long-2026-mua-ngay-tren-momo |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Mở Chrome DevTools (`Console` + `Network`) để ghi nhận mọi lỗi JS/404 trong quá trình rà từng trang sản phẩm.
2. Rà soát **Phần 3** (`L05` `4` CN nhỏ, `L06` `3` CN nhỏ, `L07` `2` CN nhỏ): đếm đủ **10 Sản phẩm Cá nhân**, **6 nhóm Sản phẩm Doanh nghiệp** & các sản phẩm con, kênh **Sản phẩm trên môi trường mạng** và trang **Công bố sản phẩm mới** (phân trang + tải PDF). Kiểm tra kỹ trang chi tiết `Xe ô tô` (Sticky Nav 3 mục, Tab Chương trình, 1 DOCX + 2 PDF, 5 FAQ), `Golden Health` (5 gói Bronze->Diamond, Chi phí tham khảo, 6 FAQ) và `Cháy nổ bắt buộc` (xem lỗi Console `idjs`).
3. Rà soát **Phần 4** (`L08` gồm `6` CN nhỏ trên cổng `bta.baolonginsurance.com.vn`): kiểm tra 4 gói quyền lợi, luồng mua 3 bước (`/dang-ky-hop-dong`) & công thức tự tính phí `Quyền lợi x Chu kỳ (Tháng/Năm)`, trang đăng nhập/tra cứu hợp đồng (`/quan-ly-dang-nhap.bhbl`), form Đề nghị bồi thường nhiều ảnh & link MUA NGAY sang MoMo. *(Dừng trước thanh toán thật.)*
4. Tick ☑ hoàn thành từng chức năng nhỏ tại **Tab 3** và từng Chức năng lớn tại **Tab 2** Google Sheet kèm chụp màn hình nếu phát hiện lỗi.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV2`

- `TC-PROD-01` — *Sản phẩm cá nhân*: Kiểm tra danh mục Sản phẩm cá nhân (/san-pham/san-pham-ca-nhan — 10 sản phẩm)
- `TC-PROD-02` — *Sản phẩm doanh nghiệp*: Kiểm tra danh mục Sản phẩm doanh nghiệp (/san-pham/san-pham-doanh-nghiep — 6 nhóm)
- `TC-PROD-03` — *Sản phẩm môi trường mạng & Công bố mới*: Kiểm tra trang Sản phẩm trên môi trường mạng & phân trang Công bố sản phẩm mới
- `TC-PROD-04` — *Chi tiết sản phẩm (Xe ô tô)*: Kiểm tra trang Bảo hiểm Xe ô tô: Sticky Nav, Tải PDF/DOCX & 5 FAQ Accordion
- `TC-PROD-05` — *Chi tiết sản phẩm (Golden Health)*: Kiểm tra trang Golden Health: Brochure PDF, 2 Tab Quyền lợi, Bảng phí tham khảo & 6 FAQ
- `TC-PROD-06` — *Chi tiết sản phẩm (Doanh nghiệp)*: Kiểm tra trang Bảo hiểm cháy nổ bắt buộc (5 khối nội dung, Carousel & Console JS)
- `TC-BTA-01` — *Bảo Tâm An (bta subdomain)*: Kiểm tra điều hướng cổng Bảo Tâm An (bta.baolonginsurance.com.vn) & form Đăng nhập
- `TC-BTA-02` — *Bảo Tâm An (Tính phí)*: Kiểm tra tính phí tự động trên Wizard mua bảo hiểm (/dang-ky-hop-dong)
- `TC-BTA-03` — *Bảo Tâm An (Wizard đăng ký)*: Kiểm tra Validation Bước 1 Wizard mua Bảo Tâm An (Thông tin người mua & NĐBH)
- `TC-BTA-04` — *Bảo Tâm An (Đề nghị bồi thường)*: Kiểm tra form Đề nghị bồi thường & Upload nhiều tập tin (/de-nghi-boi-thuong.bhbl)
- `TC-BTA-05` — *Bảo Tâm An (Tra cứu BT)*: Kiểm tra Tra cứu bồi thường Bảo Tâm An (/tra-cuu-boi-thuong.bhbl)
- `TC-BTA-06` — *Kênh bán ngoài (MoMo / TMĐT)*: Kiểm tra liên kết MUA NGAY từ bài sản phẩm online sang cổng đối tác (MoMo...)

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
