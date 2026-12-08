# Kế Hoạch Kiểm Thử & Bóc Tách Chức Năng Cá Nhân — TV3: **Nguyễn Phan Minh Hiếu**

- **Thành viên:** `TV3` — **Nguyễn Phan Minh Hiếu** | **Vai trò:** Kiểm thử Phân hệ Bồi thường & Các cổng Tra cứu / Thanh toán
- **Khối lượng kiểm thử trên Website Bảo Long:** **2 Phần** | **2 Chức năng lớn** | **8 Chức năng nhỏ hơn**
- **Trang / Cổng website kiểm thử:** https://baolonginsurance.com.vn/boi-thuong & https://tracuu.baolonginsurance.com.vn/ & https://thanhtoan.baolonginsurance.com.vn/
- **Tài liệu tổng hợp & Google Sheet:** [DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md](../DANH_SACH_CHUC_NANG_VA_KIEM_KE_A_Z.md) · Tab 2 (`Cay Chuc nang (5 Nguoi)`) · Tab 3 (`Chi tiet 68 Chuc nang`)

---

## 1. Thống kê các Phần của bạn trên Website (Phần → Chức năng lớn → Bao nhiêu chức năng nhỏ?)

| Phần phụ trách | Chức năng lớn | Số CN nhỏ hơn | Các mã CN nhỏ bên trong |
| :--- | :--- | :---: | :--- |
| Phần 5: Phân hệ Bồi thường | `L09` — 09. Bồi thường 5 nhóm nghiệp vụ, Biểu mẫu & Yêu cầu bồi thường | **4** | `CN-32, CN-33, CN-34, CN-35` |
| Phần 6: Cổng Tra cứu Thông tin & Cổng Thanh toán | `L10` — 10. Cổng Tra cứu GCNBH (Xe/Người) & Cổng Thanh toán | **4** | `CN-36, CN-37, CN-38, CN-39` |

---

## 2. Chi tiết từng Phần, Chức năng lớn & Từng Chức năng nhỏ hơn cần kiểm thử

### Phần 5: Phân hệ Bồi thường *(Gồm: 1 Chức năng lớn · 4 Chức năng nhỏ hơn)*

#### Chức năng lớn `L09`: 09. Bồi thường 5 nhóm nghiệp vụ, Biểu mẫu & Yêu cầu bồi thường *(gồm **4** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-32` | Trang tổng quan Bồi thường liệt kê đủ 5 nhóm nghiệp vụ | 5 nhóm: Sức khỏe & Du lịch, Xe cơ giới, Hàng hóa, Tàu thuyền, Tài sản Kỹ thuật; kiểm tra 5 thẻ/menu dẫn đúng chi tiết | https://baolonginsurance.com.vn/boi-thuong |
| `CN-33` | Trang chi tiết từng nhóm bồi thường (Quy trình 4 bước & HSBT) | Nội dung Quy trình 4 bước, Danh mục HSBT, Hotline 24/7 (`tel:1900545517`), ghi rõ `Áp dụng từ ngày 01/07/2026`, rà soát lỗi lặp tiêu đề `QUY TRÌNH BỒI THƯỜNG`, ký tự `/` thừa ở Footer, SĐT chuẩn `+84 28 3823 9219` (bỏ số `0` sau `+84`), nhất quán `TP. Hồ Chí Minh`, Copyright cập nhật `2026` & chuyển ngữ `VN/EN` | https://baolonginsurance.com.vn/boi-thuong/boi-thuong-bao-hiem-suc-khoe-du-lich |
| `CN-34` | Tải tài liệu PDF & Biểu mẫu Word (.docx) bồi thường | Tải 2 PDF (`Quy trình`, `HSBT`) & đủ 4 biểu mẫu Sức khỏe (`BM 01, 02, 03, 19/QT-CN-01`), kiểm tra link tải **`BM 04/QT-GĐBT-08`** trên Xe cơ giới, URL chuẩn không hậu tố `-1` (`/bao-hiem-xe-co-gioi-1`), không lỗi `404`/mã hóa font tiếng Việt | https://baolonginsurance.com.vn/boi-thuong/bao-hiem-xe-co-gioi-1 |
| `CN-35` | Form Yêu cầu giải quyết bồi thường trực tuyến | Các trường: Họ tên, SĐT, Email, Tiêu đề, Nội dung, đính kèm tệp ảnh/PDF (`IMP-01`), chống spam (`IMP-02`: Smart Verify / Turnstile / reCAPTCHA v3 & làm mới không mất dữ liệu); kiểm tra không lặp tiêu đề (`BUG-01`, `BUG-02`), không lộ sẵn validation messages trong DOM tĩnh (`BUG-05`) & gửi email xác nhận không lỗi SMTP `500` | https://baolonginsurance.com.vn/boi-thuong |

### Phần 6: Cổng Tra cứu Thông tin & Cổng Thanh toán *(Gồm: 1 Chức năng lớn · 4 Chức năng nhỏ hơn)*

#### Chức năng lớn `L10`: 10. Cổng Tra cứu GCNBH (Xe/Người) & Cổng Thanh toán *(gồm **4** chức năng nhỏ hơn)*

| Mã CN | Chức năng nhỏ hơn | Chi tiết thành phần cần kiểm thử trên Website | URL thực tế |
| :---: | :--- | :--- | :--- |
| `CN-36` | Tra cứu Giấy chứng nhận bảo hiểm — Xe cơ giới | Cổng tracuu: Số GCNBH *, Tên chủ xe, Biển kiểm soát, Số khung, Số Máy; kiểm tra cảnh báo khi bỏ trống * | https://tracuu.baolonginsurance.com.vn/ |
| `CN-37` | Tra cứu Giấy chứng nhận bảo hiểm — Con người | Chuyển loại Con người: ô nhập đổi sang Số GCNBH *, Tên NĐBH, Loại định danh (CMND/CCCD/Hộ chiếu), Số định danh | https://tracuu.baolonginsurance.com.vn/ |
| `CN-38` | Tra cứu & Thanh toán hợp đồng (thanhtoan.baolonginsurance.com.vn) | Kiểm tra 2 trường bắt buộc Số hợp đồng * & Mã số tra cứu *; validate bỏ trống và thử mã không tồn tại | https://thanhtoan.baolonginsurance.com.vn/ |
| `CN-39` | Kiểm tra an toàn đầu vào & xử lý mã không hợp lệ trên 2 cổng tra cứu | Thử chuỗi XSS/SQLi & mã sai định dạng ở Số GCNBH / Số hợp đồng xác nhận thông báo an toàn, không văng lỗi 500 | https://tracuu.baolonginsurance.com.vn/ |

---

## 3. Các bước thực hiện kiểm thử từ A đến Z
1. Mở trình duyệt Desktop + DevTools để kiểm tra tải file tài liệu, validate biểu mẫu và phản hồi HTTP.
2. Rà soát **Phần 5** (`L09` gồm `4` CN nhỏ): đối chiếu đủ 5 nhóm Bồi thường (`Sức khỏe & Du lịch`, `Xe cơ giới`, `Hàng hóa`, `Tàu thuyền`, `Tài sản Kỹ thuật`), Quy trình 4 bước, Danh mục HSBT, nhãn ngày hiệu lực (`Áp dụng từ ngày 01/07/2026`), tải thử 2 PDF & biểu mẫu Word `.docx` (`BM 01, 02, 03, 19/QT-CN-01`, `BM 04/QT-GĐBT-08`), kiểm tra lỗi lặp tiêu đề, slug `-1`, Footer (`/` thừa, Copyright `2022` -> `2026`, SĐT `+84 028...` -> `+84 28...`), kiểm tra validation Form Yêu cầu giải quyết bồi thường không lộ sẵn trong DOM tĩnh, đính kèm tệp ảnh/PDF & xác thực chống spam *(không bấm gửi đơn rác lên production)*.
3. Rà soát **Phần 6** (`L10` gồm `4` CN nhỏ): kiểm tra cổng `tracuu.baolonginsurance.com.vn` ở cả 2 loại (`Xe cơ giới` và `Con người`), cổng `thanhtoan.baolonginsurance.com.vn` (`Số hợp đồng *` & `Mã số tra cứu *`), kiểm tra cảnh báo khi bỏ trống trường `*` và thử nhập mã sai/XSS để chắc chắn không văng lỗi server 500.
4. Tick ☑ kết quả từng chức năng nhỏ tại **Tab 3** và tổng hợp Chức năng lớn tại **Tab 2** trên Google Sheet.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV3`

- `TC-CLAIM-01` — *Bồi thường (Tổng quan)*: Kiểm tra trang Bồi thường (/boi-thuong) và 5 nhóm nghiệp vụ mở tab mới
- `TC-CLAIM-02` — *Bồi thường (Sức khỏe & Du lịch)*: Kiểm tra tải 2 PDF & 4 biểu mẫu DOCX (`BM 01, 02, 03, 19/QT-CN-01`), ngày hiệu lực & không lặp tiêu đề
- `TC-CLAIM-03` — *Bồi thường (4 nghiệp vụ còn lại)*: Kiểm tra tải PDF & biểu mẫu `BM 04/QT-GĐBT-08` (Xe cơ giới), slug chuẩn không `-1` & 3 nghiệp vụ còn lại
- `TC-CLAIM-04` — *Bồi thường (Form trực tuyến)*: Kiểm tra Validation form 'Yêu cầu giải quyết bồi thường' (trường trống, sai định dạng, ẩn DOM tĩnh & upload ảnh/PDF)
- `TC-CLAIM-05` — *Bồi thường (Form trực tuyến)*: Kiểm tra xác thực chống spam (làm mới không mất dữ liệu), an toàn nhập liệu (XSS/SQLi) & phản hồi gửi mail
- `TC-LOOKUP-01` — *Cổng tra cứu (tracuu)*: Kiểm tra giao diện Cổng tra cứu GCNBH (tracuu) & chuyển đổi Xe cơ giới / Con người
- `TC-LOOKUP-02` — *Cổng tra cứu (tracuu - Xe cơ giới)*: Tra cứu GCNBH Xe cơ giới với dữ liệu thật (nếu có) và mã không tồn tại / sai biển số
- `TC-LOOKUP-03` — *Cổng tra cứu (tracuu - Con người)*: Tra cứu GCNBH Con người (Loại định danh, Số định danh & mã không tồn tại)
- `TC-LOOKUP-04` — *Cổng tra cứu (tracuu)*: Kiểm tra Validation khi bỏ trống 'Số GCNBH *' hoặc chỉ nhập khoảng trắng
- `TC-LOOKUP-05` — *Cổng tra cứu thanh toán (thanhtoan)*: Kiểm tra giao diện & Validation trường bắt buộc trên thanhtoan.baolonginsurance.com.vn
- `TC-LOOKUP-06` — *Cổng tra cứu thanh toán (thanhtoan)*: Tra cứu thanh toán với mã hợp đồng / mã tra cứu không tồn tại & giá trị biên
- `TC-LOOKUP-07` — *Cổng tra cứu (tracuu & thanhtoan)*: Kiểm tra an toàn nhập liệu (XSS / SQLi) trên cả hai cổng tracuu và thanhtoan

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*

---

## 5. Tổng Hợp Lỗi Phát Hiện Từ Kiểm Thử Thực Tế (`CN-33`, `CN-34`, `CN-35`) & Trạng Thái Khắc Phục Trên Django

| Mã lỗi / Đề xuất | Phạm vi | Mô tả phát hiện trên Website gốc (`baolonginsurance.com.vn`) | Khắc phục trên Project Django (`BaoLong_Nhom2`) |
| :--- | :---: | :--- | :--- |
| `BUG-01` | `CN-33`, `CN-35` | Lặp tiêu đề 2 lần (`QUY TRÌNH BỒI THƯỜNG` / `Bồi thường`) | Đã sửa chỉ render 1 tiêu đề `<h1>` duy nhất (`overview.html`, `guide_detail.html`) |
| `BUG-02` | `CN-35` | Chồng chéo 3 tiêu đề gần giống nhau tại khu vực Form | Tinh gọn thành 1 tiêu đề + 1 mô tả phụ trong `_claim_form.html` |
| `BUG-03` | `CN-33`, `CN-35` | Ký tự `/` đứng lẻ loi ở phần chân trang (Footer) | Đã rà soát sạch HTML `footer.html`, không còn ký tự `/` thừa |
| `BUG-04` | `CN-33..35` | Copyright vẫn ghi `2022`; SĐT `+84 028 3823 9219` sai chuẩn quốc tế; `Tp Hồ Chí Minh` không nhất quán | Cập nhật `Copyright © {% now "Y" %} Bao Long Insurance`, chuẩn `+84 28 3823 9219` (`tel:`), `mailto:`, đồng bộ `TP. Hồ Chí Minh` |
| `BUG-05` | `CN-34`, `CN-35` | Chuỗi validation messages render sẵn trong DOM tĩnh và dính liền nhau | Ẩn hoàn toàn khỏi DOM tĩnh; JS render động khi submit lỗi & Django `.errorlist` hiển thị riêng dưới từng trường |
| `CN-33` (Ngày) | `CN-33` | Hiển thị `01/07/2026` dễ hiểu nhầm là ngày đăng thay vì ngày hiệu lực | Bổ sung `ClaimGuide.effective_date` hiển thị rõ **`Áp dụng từ ngày: 01/07/2026`** |
| `CN-34` (Link & Slug) | `CN-34` | Thiếu link tải biểu mẫu `BM 04/QT-GĐBT-08` (Mục 3 Xe cơ giới) và slug bị dư `-1` (`/bao-hiem-xe-co-gioi-1`) | Bổ sung đủ `BM 01, 02, 03, 19/QT-CN-01` & `BM 04/QT-GĐBT-08` kèm API tải PDF/DOCX `HTTP 200`, slug chuẩn `/boi-thuong/xe-co-gioi/` (301 redirect slug `-1`) |
| `IMP-01` | `CN-35` | Thiếu trường đính kèm tệp ảnh/PDF chứng từ bồi thường | Hỗ trợ `attachment` (`.jpg/.jpeg/.png/.pdf/.doc/.docx`, tối đa `5MB`) kiểm tra 2 lớp Client + Server |
| `IMP-02` | `CN-35` | CAPTCHA ảnh truyền thống khó nhìn trên mobile, dễ lỗi tải ảnh | Thay bằng **Smart Verify** thân thiện (nút **Làm mới mã** AJAX không mất dữ liệu đang nhập + Honeypot), sẵn sàng tích hợp **Cloudflare Turnstile / Google reCAPTCHA v3** |
