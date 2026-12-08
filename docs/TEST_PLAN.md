# Kế Hoạch Kiểm Thử Website Chính Bảo Long Insurance (Nhóm 5 Người)

**Phiên bản:** 3.0 (Kiểm thử toàn diện từ A đến Z website chính thực tế)  
**Ngày lập:** 02/12/2026  
**Trưởng nhóm (Test Lead):** **Đỗ Ngọc Phát (`TV1`)**  
**Quy mô nhóm thực thi:** **5 thành viên** (`TV1` – `TV5`)  
**Đối tượng kiểm thử chính:** Website chính thức [https://baolonginsurance.com.vn/](https://baolonginsurance.com.vn/) và các cổng liên kết chính thức (`tracuu.baolonginsurance.com.vn`, `thanhtoan.baolonginsurance.com.vn`, `bta.baolonginsurance.com.vn`, `bctn20xx.baolonginsurance.com.vn`)

---

## 1. Mục tiêu & Phạm vi kiểm thử

### 1.1. Mục tiêu
- Kiểm thử **từ A đến Z** toàn bộ giao diện, luồng điều hướng, bộ lọc, tìm kiếm, biểu mẫu nhập liệu, tải/đính kèm tài liệu, tính phí trực tuyến, cổng tra cứu và tính tương thích thiết bị/trình duyệt của website chính **Bảo Long Insurance**.
- Thiết lập bảng phân công rõ ràng cho **5 thành viên** (**12 Test Case / người**, tổng **60 Test Case**, toàn bộ bắt đầu từ `Not Run`) kèm **5 bản hướng dẫn thực hành riêng cho từng thành viên**.
- Áp dụng **vòng kiểm tra chéo 5 chiều** để đảm bảo không sót lỗi hiển thị, lỗi liên kết hay lỗi nghiệp vụ.

### 1.2. Phạm vi kiểm thử (In-Scope — 100% tính năng thực tế của site chính)
1. **Header, Tìm kiếm, Đa ngôn ngữ & Thành phần dùng chung**:
   - Logo (`BAO LONG INSURANCE`), ô `Tìm kiếm` (`SearchResults.aspx?q=...`), nút Hotline `1900 545517`, chuyển ngôn ngữ `VN` ↔ `EN` (`/en-US/`).
   - Thanh điều hướng **11 mục chính** + toàn bộ submenu xổ xuống, Breadcrumb trên trang con, Footer (4 cột liên kết, giấy phép `71GP/KDBH`, Facebook & YouTube) và 4 nút nổi góc dưới phải (lên đầu trang, điện thoại, Messenger, Zalo OA).
2. **Trang chủ & 11 phân hệ trên `baolonginsurance.com.vn`**:
   - `Trang chủ`: 8 slide Banner (`<`/`>`), `SẢN PHẨM NỔI BẬT` (9 sản phẩm), `BẢO HIỂM THEO NHU CẦU` (2 tab Doanh nghiệp / Cá nhân), `CHỨNG NHẬN - GIẢI THƯỞNG` (2025–2018), `TIN TỨC - SỰ KIỆN`, thanh liên kết nhanh 4 khối.
   - `Giới thiệu` (`/gioi-thieu`): `#about-1` đến `#about-4` (timeline 1995–2025, 3 tab cơ cấu tổ chức + nút `XEM THÊM`/`RÚT GỌN`) và `#about-6` (PDF thành tựu).
   - `Sản phẩm` (`/san-pham/...`): Cá nhân (10 sản phẩm), Doanh nghiệp (6 nhóm), Sản phẩm trên môi trường mạng, Công bố sản phẩm mới (phân trang), trang chi tiết sản phẩm (`Xe ô tô`, `Golden Health`, `Cháy nổ bắt buộc`...).
   - `Nhà đầu tư` (`/nha-dau-tu`): 5 chuyên mục (`#section-1` Báo cáo tài chính, `#section-2` Báo cáo thường niên + microsite `bctn2022–2025` & PDF `2017–2021`, `#section-3` Thông tin cổ đông, `#section-4` Báo cáo quản trị rủi ro, `#section-5` Điều lệ), bộ lọc `Năm` AJAX theo dải từng mục (`BCTC 2026–2015`, `BCTN 2025–2017`, `Cổ đông 2026–2020`, `QTRR 2026–2023`, `Tất cả`) và tải PDF.
   - `Bồi thường` (`/boi-thuong`): 5 nhóm nghiệp vụ, nhãn ngày hiệu lực (`Áp dụng từ ngày 01/07/2026`), tải PDF quy trình/HSBT và đủ biểu mẫu `.docx` (`BM 01, 02, 03, 19/QT-CN-01`, `BM 04/QT-GĐBT-08`), kiểm tra không lặp tiêu đề/slug `-1`, form `Yêu cầu giải quyết bồi thường` (không lộ lỗi DOM tĩnh, hỗ trợ upload ảnh/PDF & xác thực chống spam/email xác nhận).
   - `Tuyển dụng - Đại lý`:
     - `Tuyển dụng` (`/tuyen-dung-dai-ly/tuyen-dung`): Bộ lọc, bảng **5 vị trí** đang mở (2026), chi tiết accordion chứa sẵn iframe inline `JobApplyDialog.aspx` (`rar/zip/doc/docx/pdf, < 1MB`, checkbox bảo mật, CAPTCHA, nút `GỬI`) & carousel Tin tức nhân sự.
     - `Đại lý` (`/tuyen-dung-dai-ly/dai-ly`): Sticky nav 5 mục (`#section-1..#section-5`), 3 FAQ, form `Đăng ký làm đại lý` (34 Tỉnh/Thành → Phường/Xã 2 cấp, lịch Telerik `RadDatePicker Ngày cấp`, Giới tính radio, CMND/CCCD, CAPTCHA; *lưu ý form Đại lý thực tế không có checkbox điều khoản*).
   - `Mạng lưới` (`/mang-luoi`): Bộ lọc liên động `Tỉnh/Thành phố` (25 tỉnh) → `Xã/Phường`, bản đồ Google Maps tương tác và danh sách chi nhánh.
   - `Tin tức - Sự kiện` (`/tin-tuc`): 4 chuyên mục, phân trang `?pagenumber=...`, chi tiết bài viết (chia sẻ MXH, `Tin liên quan`).
   - `Liên hệ` (`/lien-he`): 2 PDF quy trình khách hàng, thông tin trụ sở và form liên hệ (`Họ và tên`, `SĐT`, `Email`, `Nội dung`, CAPTCHA).
   - `Chính sách` (`/chinh-sach`): File PDF song ngữ `Bảo vệ và xử lý dữ liệu cá nhân`.
3. **3 Cổng subdomain liên kết chính thức**:
   - `https://tracuu.baolonginsurance.com.vn/` (`Cổng tra cứu Giấy chứng nhận bảo hiểm`: `Xe cơ giới` & `Con người`).
   - `https://thanhtoan.baolonginsurance.com.vn/` (`Cổng thanh toán hợp đồng bảo hiểm`: `Số hợp đồng *` & `Mã số tra cứu *`).
   - `https://bta.baolonginsurance.com.vn/` (`Bảo Tâm An`: Đăng nhập, Wizard đăng ký 3 bước tính phí tự động `/dang-ky-hop-dong`, Đề nghị bồi thường `/de-nghi-boi-thuong.bhbl`, Tra cứu bồi thường `/tra-cuu-boi-thuong.bhbl`).
4. **Kỹ thuật kiểm thử áp dụng đầy đủ**:
   - Functional / UI / Broken Links, Negative / Boundary / Form & CAPTCHA Validation, Search & Cascading Filters, Upload / Download tệp, Auto Calculation (`bta`), Security đầu vào (`XSS`, `SQLi`, Mixed Content `http://`), Responsive (`375x812` `#mobileMenu` & `768x1024`), Cross-Browser (`Chrome` & `Edge`) + Console/Network Audit, và Performance (`Slow 3G`).

### 1.3. Quy tắc an toàn bắt buộc khi test trên website thật (Production)
- **KHÔNG gửi spam dữ liệu thật**: Với các form có CAPTCHA (`Liên hệ`, `Yêu cầu bồi thường`, `Ứng tuyển CV`, `Đăng ký đại lý`) và wizard `Bảo Tâm An`, chỉ test đến bước kiểm tra UI, tính phí, validate định dạng/tệp đính kèm, tick checkbox và nhập sai/trống CAPTCHA — **tuyệt đối không** spam đơn rác vào email nhân sự/CSKH hoặc thực hiện giao dịch thanh toán tiền thật.
- **KHÔNG dùng công cụ tự động vượt CAPTCHA** hay thử tấn công tải nặng (DoS/Brute-force).

---

## 2. Cơ cấu nhân sự & Kế hoạch riêng từng thành viên

| Mã TV | Thành viên | Vai trò | Phạm vi phụ trách chính (`12` cases) | Kiểm tra chéo | Bản kế hoạch chi tiết A–Z |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **TV1** | **Đỗ Ngọc Phát** | **Trưởng nhóm (Test Lead)** | Điều phối chung, Smoke Test, Header, 11 Menu, Tìm kiếm (`SearchResults.aspx`), Đa ngôn ngữ `VN`/`EN`, Trang chủ, 4 nút nổi, Footer | Kiểm tra chéo `TV3` (*Nguyễn Phan Minh Hiếu*) | [TV1_DoNgocPhat.md](./plans/TV1_DoNgocPhat.md) |
| **TV2** | **Lâm Chí Vĩ** | **Product & Online Purchase** | Sản phẩm Cá nhân (10 SP), Doanh nghiệp (6 nhóm), Môi trường mạng, Công bố mới, Chi tiết SP (`Xe ô tô`, `Golden Health`, `Cháy nổ`), Cổng `Bảo Tâm An` (`bta`) & link `MoMo` | Kiểm tra chéo `TV1` (*Đỗ Ngọc Phát*) | [TV2_LamChiVi.md](./plans/TV2_LamChiVi.md) |
| **TV3** | **Nguyễn Phan Minh Hiếu** | **Claims & Lookup Portal** | `Bồi thường` (5 nhóm, PDF/DOCX, Form yêu cầu BT), Cổng `tracuu.baolonginsurance.com.vn` (`Xe cơ giới`/`Con người`), Cổng `thanhtoan.baolonginsurance.com.vn` | Kiểm tra chéo `TV4` (*Huỳnh Thị Kim Trang*) | [TV3_NguyenPhanMinhHieu.md](./plans/TV3_NguyenPhanMinhHieu.md) |
| **TV4** | **Huỳnh Thị Kim Trang** | **Network, HR & Investor** | `Mạng lưới` (Google Maps + lọc 25 Tỉnh/Xã), `Tuyển dụng` (upload CV `<1MB` iframe), `Đại lý` (34 Tỉnh/Xã + Telerik Datepicker), `Nhà đầu tư` (5 mục + lọc `Năm` + `bctn20xx` + Footer anchors) | Kiểm tra chéo `TV5` (*Nguyễn Thị Yến Nhi*) | [TV4_HuynhThiKimTrang.md](./plans/TV4_HuynhThiKimTrang.md) |
| **TV5** | **Nguyễn Thị Yến Nhi** | **Content, Contact & Cross-Platform** | `Giới thiệu` (`#about-1..4, #about-6`), `Chính sách` (PDF), `Tin tức - Sự kiện`, `Liên hệ` (2 PDF + Form), Responsive (`375px`/`768px`), Cross-Browser (Chrome/Edge + Console), `Slow 3G` & `HTTPS/Sitemap` | Kiểm tra chéo `TV2` (*Lâm Chí Vĩ*) | [TV5_NguyenThiYenNhi.md](./plans/TV5_NguyenThiYenNhi.md) |

---

## 3. Lộ trình thực hiện kiểm thử 4 ngày

```mermaid
flowchart LR
    D1["Ngày 1: Trưởng nhóm Đỗ Ngọc Phát họp kick-off & cả nhóm chạy Smoke Test 11 menu + 3 cổng"] --> D2["Ngày 2: 5 thành viên chạy sâu 60 Test Case (12 case/người) theo bản kế hoạch riêng"]
    D2 --> D3["Ngày 3: Chạy vòng Kiểm tra chéo 5 chiều, Responsive 375px/768px, Slow 3G & Console Audit"]
    D3 --> D4["Ngày 4: Xác minh chéo danh sách Bug, tổng hợp báo cáo & Trưởng nhóm ký nghiệm thu"]
```

- **Ngày 1 (Sáng):** Trưởng nhóm **Đỗ Ngọc Phát** thống nhất quy tắc không spam form thật, phân phát 5 bản hướng dẫn và cả nhóm mở bảng [TEST_CASES.csv](./TEST_CASES.csv) hoặc [Google Sheet theo dõi 5 Tab](https://docs.google.com/spreadsheets/d/12XhMGniwjyhmzuFtRezmts1QRfxpLxM6bfv6nrQq5DY/edit) (Tab 2 `Cay Chuc nang (5 Nguoi)`, Tab 3 `Chi tiet 68 Chuc nang`, Tab 4 `Theo doi Test (60 Cases)` đều ở trạng thái khởi tạo). Cả 5 bạn chạy Smoke Test toàn bộ đường dẫn chính.
- **Ngày 1 (Chiều) – Ngày 2:** Mỗi thành viên rà đủ **Phần → Chức năng lớn → Chức năng nhỏ** được chia trên website Bảo Long theo file hướng dẫn riêng trong `docs/plans/`, tick ☑ tiến độ kiểm thử chức năng ở Tab 2 & Tab 3 Google Sheet, đồng thời thực thi đủ `12` Test Case (`TC-...`) ở Tab 4 Google Sheet / [TEST_CASES.csv](./TEST_CASES.csv) và chụp ảnh màn hình mọi lỗi phát hiện.
- **Ngày 3:** Thực hiện kiểm tra chéo các kịch bản Test Case trong Tab 4 (`Theo doi Test (60 Cases)`) theo vòng: `TV1 → TV3 → TV4 → TV5 → TV2 → TV1` (dòng `2. Test chéo` tự mở khóa sáng vàng ngay dưới dòng test chính với bộ Option riêng). Riêng `TV5` điều phối rà soát Responsive (`375x812`, `768x1024`), Cross-browser (`Chrome` vs `Edge`), `Slow 3G` và lỗi JS Console/Network.
- **Ngày 4:** Kiểm tra lại toàn bộ Bug đã ghi, phân loại mức `S1–S4`, đối chiếu kiểm kê đủ **11 Phần / 18 Chức năng lớn / 68 mã Chức năng nhỏ (tách 71 luồng kiểm thử chi tiết)** của website Bảo Long theo [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](./DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) ([CSV](./CHUC_NANG_WEBSITE_A_Z.csv)) trên Tab 2–Tab 3 Google Sheet (Tab 1 chỉ hiển thị trạng thái tiến độ tổng hợp, không tính cột đếm lỗi). Trưởng nhóm **Đỗ Ngọc Phát** tổng hợp tỷ lệ `Pass/Done` và xuất báo cáo cuối kỳ.

---

## 4. Phân loại lỗi, Mẫu Bug Report & Tiêu chí hoàn thành

### 4.1. Mức độ nghiêm trọng (Severity)
| Mức độ | Tên gọi | Mô tả tiêu chuẩn |
| :---: | :--- | :--- |
| **S1** | **Blocker** | Trang trắng / HTTP `500`, không truy cập được trang chủ/11 menu, hỏng chức năng tra cứu `tracuu`/`thanhtoan` hoặc tính phí `bta`. |
| **S2** | **Critical** | Link hỏng (`404`) vào tài liệu thật, trỏ file mẫu giả `file-examples.com`, redirect sai (`Tra cứu hợp đồng` trên `bta` quay về `/`), gãy URL `http://~/...`, lỗ hổng `XSS`/`SQLi`. |
| **S3** | **Major** | Lỗi bộ lọc/phân trang, bản `/en-US/` thiếu dữ liệu/link sai, vỡ layout trên `375px`/`768px`, lỗi JS Console (`idjs`, `TypeError`, `401`) ảnh hưởng trải nghiệm. |
| **S4** | **Minor** | Tráo file icon 2 tab trên Trang chủ, Footer đảo `#section-4`/`#section-5`, logo còn dùng `http://`, lỗi chính tả nhỏ. |

### 4.2. Mẫu ghi nhận Bug chuẩn
```markdown
- **Bug ID:** BUG-001
- **Test Case:** TC-IR-03 | **Người báo cáo:** TV4 - Huỳnh Thị Kim Trang | **Mức độ:** S2 - Critical
- **Trình duyệt / Thiết bị:** Chrome / Windows / 1440x900
- **URL:** https://baolonginsurance.com.vn/nha-dau-tu
- **Các bước tái hiện:** Mở mục Thông tin cổ đông -> kiểm tra các tài liệu giai đoạn 2020–2022.
- **Kết quả thực tế (Actual Result):** [Ghi nhận quan sát thực tế khi chạy]
- **Trạng thái (Status):** `Fail` | **Bug ID:** BUG-001
- **Kết quả mong đợi (Expected Result):** Dẫn tới đúng file PDF tài liệu cổ đông chính thức của Bảo Long.
- **Bằng chứng (Evidence):** [Ảnh chụp màn hình / URL lỗi / Console log]
```

### 4.3. Tiêu chí nghiệm thu báo cáo kiểm thử (Exit Criteria)
- `60/60` Test Case đã chạy đủ (không còn `Not Run`).
- `100%` lỗi phát hiện có đủ `Bug_ID`, bước tái hiện, mức độ `S1–S4` và ảnh/video minh họa.
- Đủ 5 chữ ký xác nhận của nhóm:

| Mã TV | Vai trò | Họ và tên | Kết quả tham gia & Xác nhận | Ngày ký |
| :---: | :--- | :--- | :--- | :--- |
| **TV1** | **Trưởng nhóm (Test Lead)** | **Đỗ Ngọc Phát** | `[ ] Hoàn thành` | `.../.../2026` |
| **TV2** | Product & Online Purchase Tester | **Lâm Chí Vĩ** | `[ ] Hoàn thành` | `.../.../2026` |
| **TV3** | Claims & Lookup Portal Tester | **Nguyễn Phan Minh Hiếu** | `[ ] Hoàn thành` | `.../.../2026` |
| **TV4** | Network, HR & Investor Tester | **Huỳnh Thị Kim Trang** | `[ ] Hoàn thành` | `.../.../2026` |
| **TV5** | Content, Contact & Cross-Platform Tester | **Nguyễn Thị Yến Nhi** | `[ ] Hoàn thành` | `.../.../2026` |
