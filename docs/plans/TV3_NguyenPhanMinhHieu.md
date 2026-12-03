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
| `CN-33` | Trang chi tiết từng nhóm bồi thường (Quy trình 4 bước & HSBT) | Nội dung Quy trình 4 bước, Danh mục Hồ sơ bồi thường và số Hotline hỗ trợ 24/7 trên từng nhóm | https://baolonginsurance.com.vn/boi-thuong/boi-thuong-bao-hiem-suc-khoe-du-lich |
| `CN-34` | Tải tài liệu PDF & Biểu mẫu Word (.docx) bồi thường | Tải các biểu mẫu BM 01, 02, 03, 19, BM04... (.docx) và PDF quy trình/HSBT xác nhận không lỗi 404 | https://baolonginsurance.com.vn/boi-thuong/bao-hiem-xe-co-gioi-1 |
| `CN-35` | Form Yêu cầu giải quyết bồi thường trực tuyến | Các trường: Họ tên, SĐT, Email, Tiêu đề, Nội dung, CAPTCHA; kiểm tra validate rỗng/sai định dạng & CAPTCHA (không gửi spam thật) | https://baolonginsurance.com.vn/boi-thuong |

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
2. Rà soát **Phần 5** (`L09` gồm `4` CN nhỏ): đối chiếu đủ 5 nhóm Bồi thường (`Sức khỏe & Du lịch`, `Xe cơ giới`, `Hàng hóa`, `Tàu thuyền`, `Tài sản Kỹ thuật`), Quy trình 4 bước, Danh mục HSBT, tải thử PDF & biểu mẫu Word `.docx` (`BM 01, 02, 03, 19, BM04...`), và kiểm tra validation Form Yêu cầu giải quyết bồi thường *(không bấm gửi đơn rác khi gặp CAPTCHA)*.
3. Rà soát **Phần 6** (`L10` gồm `4` CN nhỏ): kiểm tra cổng `tracuu.baolonginsurance.com.vn` ở cả 2 loại (`Xe cơ giới` và `Con người`), cổng `thanhtoan.baolonginsurance.com.vn` (`Số hợp đồng *` & `Mã số tra cứu *`), kiểm tra cảnh báo khi bỏ trống trường `*` và thử nhập mã sai/XSS để chắc chắn không văng lỗi server 500.
4. Tick ☑ kết quả từng chức năng nhỏ tại **Tab 3** và tổng hợp Chức năng lớn tại **Tab 2** trên Google Sheet.

---

## 4. Bộ `12` Test Case chi tiết thuộc phần của `TV3`

- `TC-CLAIM-01` — *Bồi thường (Tổng quan)*: Kiểm tra trang Bồi thường (/boi-thuong) và 5 nhóm nghiệp vụ mở tab mới
- `TC-CLAIM-02` — *Bồi thường (Sức khỏe & Du lịch)*: Kiểm tra tải 2 PDF & 4 biểu mẫu DOCX tại Bồi thường Sức khỏe, Du lịch
- `TC-CLAIM-03` — *Bồi thường (4 nghiệp vụ còn lại)*: Kiểm tra tải PDF & biểu mẫu DOCX của Xe cơ giới, Hàng hóa, Tàu thuyền, Tài sản Kỹ thuật
- `TC-CLAIM-04` — *Bồi thường (Form trực tuyến)*: Kiểm tra Validation form 'Yêu cầu giải quyết bồi thường' (trường trống & sai định dạng)
- `TC-CLAIM-05` — *Bồi thường (Form trực tuyến)*: Kiểm tra CAPTCHA & an toàn nhập liệu (XSS / SQLi) trên form Yêu cầu bồi thường
- `TC-LOOKUP-01` — *Cổng tra cứu (tracuu)*: Kiểm tra giao diện Cổng tra cứu GCNBH (tracuu) & chuyển đổi Xe cơ giới / Con người
- `TC-LOOKUP-02` — *Cổng tra cứu (tracuu - Xe cơ giới)*: Tra cứu GCNBH Xe cơ giới với dữ liệu thật (nếu có) và mã không tồn tại / sai biển số
- `TC-LOOKUP-03` — *Cổng tra cứu (tracuu - Con người)*: Tra cứu GCNBH Con người (Loại định danh, Số định danh & mã không tồn tại)
- `TC-LOOKUP-04` — *Cổng tra cứu (tracuu)*: Kiểm tra Validation khi bỏ trống 'Số GCNBH *' hoặc chỉ nhập khoảng trắng
- `TC-LOOKUP-05` — *Cổng tra cứu thanh toán (thanhtoan)*: Kiểm tra giao diện & Validation trường bắt buộc trên thanhtoan.baolonginsurance.com.vn
- `TC-LOOKUP-06` — *Cổng tra cứu thanh toán (thanhtoan)*: Tra cứu thanh toán với mã hợp đồng / mã tra cứu không tồn tại & giá trị biên
- `TC-LOOKUP-07` — *Cổng tra cứu (tracuu & thanhtoan)*: Kiểm tra an toàn nhập liệu (XSS / SQLi) trên cả hai cổng tracuu và thanhtoan

*(Xem đầy đủ kịch bản test & cập nhật trạng thái tại [TEST_CASES.md](../TEST_CASES.md), [TEST_CASES.csv](../TEST_CASES.csv) và Google Sheet Tab 4 `Theo doi Test (60 Cases)`.)*
