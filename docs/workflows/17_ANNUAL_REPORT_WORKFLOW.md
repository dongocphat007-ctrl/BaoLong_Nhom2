# Workflow Chức Năng: Tự Động Sinh & Công Bố Báo Cáo Thường Niên Hằng Năm

- **Phạm vi:** Phân hệ Quan hệ Nhà đầu tư (`investors` + `core`) — Website Bảo hiểm Bảo Long (`BaoLong_Nhom2`)
- **Mục tiêu:**
  1. Hằng năm hệ thống **tự động sinh Báo cáo thường niên (BCTN)** không cần lập trình lại.
  2. Trang BCTN **mặc định hiển thị năm mới nhất đã công bố**.
  3. Cổ đông & người dùng luôn **xem lại được nguyên vẹn dữ liệu, biểu đồ và PDF của các năm cũ**.
  4. Áp dụng quy trình kiểm soát **`Nháp (Draft) → Đã công bố (Published)`** để không lộ số liệu chưa kiểm toán.

---

## 1. Sơ Đồ Luồng Tổng Thể (End-to-End Workflow)

```mermaid
flowchart TD
    T1["1A. Lịch tự động hằng năm (01/04 hoặc 01/01)"] --> C1{"Đã có Snapshot cho năm Y chưa?"}
    T2["1B. Admin bấm nút Sinh BCTN trong Django Admin"] --> C1

    C1 -- "Đã tồn tại" --> S0["Dừng tạo mới để bảo vệ dữ liệu năm cũ"]
    C1 -- "Chưa có" --> AGG["2. Tự động tổng hợp số liệu nghiệp vụ năm Y"]

    AGG --> D1["Doanh thu phí & đơn hàng (orders)"]
    AGG --> D2["Hồ sơ & chi trả bồi thường (claims)"]
    AGG --> D3["Số sản phẩm, 25 tỉnh/46+ chi nhánh (products, network)"]
    AGG --> D4["Giải thưởng, cột mốc & Linh vật năm Y (core, cms)"]

    D1 & D2 & D3 & D4 --> SNAP["3. Lưu bản ghi AnnualReportSnapshot năm Y (Trạng thái: Draft)"]
    SNAP --> PDF["4. Tự động kết xuất tệp PDF BCTN năm Y"]
    PDF --> REV["5. Nhân sự Tài chính / Admin rà soát & bổ sung Thông điệp HĐQT"]

    REV --> CHECK{"Duyệt công bố?"}
    CHECK -- "Chưa đạt (còn Draft)" --> KEEP["Giữ nguyên năm cũ làm mặc định ngoài website"]
    CHECK -- "Bấm Xuất bản (Published)" --> SYNC["6. Tự đồng bộ sang InvestorDocument (BCTN năm Y)"]

    SYNC --> WEB["7. Giao diện tự động cập nhật: Mặc định mở năm mới nhất (max year Published)"]
    WEB --> OLD["Các năm trước tự lùi thành danh sách Xem lại năm cũ (bất biến số liệu & PDF)"]
```

---

## 2. Sơ Đồ Tuần Tự Tương Tác (Sequence Diagram)

```mermaid
sequenceDiagram
    autonumber
    participant Cron as "Bộ lập lịch / Lệnh hệ thống"
    participant DB as "Database (Snapshot & Apps)"
    participant Admin as "Nhân viên / Django Admin"
    participant Web as "Website /nha-dau-tu/"
    participant User as "Cổ đông / Khách xem"

    Cron->>DB: Kiểm tra BCTN năm mục tiêu Y
    alt Chưa có bản ghi năm Y
        Cron->>DB: Truy vấn tổng hợp orders, claims, products, network, core theo năm Y
        Cron->>DB: Lưu AnnualReportSnapshot(year=Y, status=draft) + tạo PDF năm Y
    else Đã có bản ghi năm Y
        Cron-->>DB: Giữ nguyên, không ghi đè dữ liệu cũ
    end

    User->>Web: Truy cập /nha-dau-tu/bao-cao-thuong-nien/
    Web->>DB: Lấy bản ghi Published có year lớn nhất
    Web-->>User: Hiển thị mặc định năm mới nhất đã duyệt + danh sách năm cũ

    Admin->>DB: Xem trước bản Draft năm Y, chỉnh thông điệp / chỉ số
    Admin->>DB: Bấm Xuất bản (Draft -> Published)
    DB->>DB: Tự động đồng bộ InvestorDocument (category=bctn, year=Y)

    User->>Web: Truy cập lại /nha-dau-tu/bao-cao-thuong-nien/
    Web-->>User: Tự động chuyển mặc định sang năm Y vừa công bố
    User->>Web: Chọn xem năm cũ (ví dụ /2024/ hoặc /2023/)
    Web-->>User: Trả về nguyên trạng Snapshot & PDF của năm đã chọn
```

---

## 3. Vòng Đời Trạng Thái Báo Cáo (State Machine)

```mermaid
stateDiagram-v2
    [*] --> Draft : "Tự sinh theo lịch hoặc Admin tạo"
    Draft --> Draft : "Chỉnh sửa thông điệp, cập nhật số liệu kiểm toán"
    Draft --> Published : "Admin duyệt Xuất bản"
    Published --> Published : "Tự động đặt làm năm mặc định nếu year lớn nhất"
    Published --> ArchivedView : "Khi năm Y+1 được Xuất bản (vẫn xem lại nguyên vẹn)"
    Published --> Draft : "Admin thu hồi tạm thời nếu cần hiệu đính"
```

---

## 4. Chi Tiết Từng Bước Trong Quy Trình

| Bước | Thành phần xử lý | Hành động cụ thể | Kết quả đầu ra |
| :---: | :--- | :--- | :--- |
| **Bước 1** | **Trigger hằng năm** | Chạy tự động theo lịch định kỳ (Windows Task Scheduler / Cron / kiểm tra mốc ngày `01/04` hoặc `01/01`) hoặc nhân viên bấm nút **Sinh BCTN năm mới** trong Django Admin. | Xác định năm tài chính mục tiêu `Y` (thường là `current_year - 1` nếu chốt sau Q1, hoặc `current_year`). |
| **Bước 2** | **Kiểm tra chống trùng** | Kiểm tra `AnnualReportSnapshot.objects.filter(year=Y).exists()`. | Nếu đã có: tuyệt đối **không ghi đè** dữ liệu đã chốt; nếu chưa có: chạy bước tổng hợp. |
| **Bước 3** | **Tổng hợp Snapshot** | Truy vấn số liệu năm `Y` từ `orders` (doanh thu phí, số hợp đồng), `claims` (hồ sơ bồi thường), `products` (số sản phẩm), `network` (25+ tỉnh, 46+ chi nhánh), `cms`/`core` (cột mốc, giải thưởng, linh vật 12 con giáp của năm `Y`). | 1 bản ghi cố định theo từng năm `Y` (số liệu năm cũ không bao giờ bị sai lệch khi sang năm mới). |
| **Bước 4** | **Kết xuất PDF & Draft** | Kết xuất tệp `.pdf` tóm tắt BCTN năm `Y` và lưu bản ghi ở trạng thái **`Nháp (Draft)`**. | Bản nháp chỉ hiển thị cho nhân viên trong Admin xem trước; ngoài web vẫn giữ năm mới nhất trước đó. |
| **Bước 5** | **Rà soát & Xuất bản** | Tài chính / Ban Lãnh đạo mở xem trước trong Django Admin, chỉnh thông điệp Chủ tịch HĐQT (hoặc đính kèm PDF thiết kế riêng nếu có), rồi bấm **`Xuất bản (Published)`**. | Cập nhật `status = published` và tự động tạo/cập nhật mục tương ứng trong `InvestorDocument` (`#section-2`). |
| **Bước 6** | **Hiển thị mặc định & Xem năm cũ** | URL chính `/nha-dau-tu/bao-cao-thuong-nien/` tự lấy `Published` có `year` lớn nhất làm mặc định; đường dẫn `/nha-dau-tu/bao-cao-thuong-nien/<year>/` và thanh chọn năm cho phép mở lại mọi năm cũ. | Trang chính luôn là năm mới nhất; mọi năm cũ (`2025`, `2024`, `2023`...) đều xem lại đầy đủ và tải được PDF riêng từng năm. |

---

## 5. Quy Tắc An Toàn Dữ Liệu Bắt Buộc (Guardrails)

1. **Bất biến dữ liệu quá khứ:** Mỗi năm chỉ có 1 bản Snapshot riêng; việc sinh năm mới (`2027`, `2028`...) chỉ thêm bản ghi mới, **không chỉnh sửa hay xóa số liệu của các năm trước**.
2. **Không tự động lộ bản Nháp:** Chỉ các báo cáo có trạng thái `Published` mới xuất hiện trên trang `/nha-dau-tu/`, Microsite BCTN và dropdown chọn năm cho khách truy cập.
3. **Không viết cứng năm trên giao diện:** Mọi tiêu đề (`Năm ...`, `Hành trình từ 1995 đến ...`), biểu đồ 5 năm gần nhất và liên kết "Báo cáo thường niên mới nhất" đều đọc động từ DB/năm hệ thống.
4. **Song ngữ đầy đủ (`VN ↔ EN`):** Số liệu, nhãn biểu đồ, thông điệp và linh vật năm của mọi BCTN (mới nhất lẫn năm cũ) đều dùng được cho cả tiếng Việt và tiếng Anh.

---

## 6. Danh Sách Thành Phần Dự Kiến Khi Triển Khai Code (Giai Đoạn Tiếp Theo)

*(Tài liệu này là bước thiết kế Workflow; chưa thay đổi mã nguồn ứng dụng cho tới khi xác nhận triển khai.)*

1. **`investors/models.py`:** Thêm model `AnnualReportSnapshot` (lưu `year` unique, chỉ số tổng hợp, thông điệp, linh vật năm, `pdf_file`, `status` `draft`/`published`, liên kết `investor_document`).
2. **`investors/management/commands/generate_annual_report.py`:** Lệnh tổng hợp số liệu theo năm, tạo PDF và sinh bản `Draft` an toàn (idempotent).
3. **`investors/admin.py`:** Thêm giao diện quản trị Snapshot kèm nút 1-click **"Sinh BCTN năm mới"** và **"Xuất bản / Thu hồi"** + nút **"Xem trước"**.
4. **`investors/views.py` & `investors/urls.py`:** Thêm view Microsite động `/nha-dau-tu/bao-cao-thuong-nien/` (mặc định năm `Published` mới nhất) và `/nha-dau-tu/bao-cao-thuong-nien/<int:year>/` (xem lại năm cũ + thanh chọn năm + nút tải PDF từng năm).
5. **`templates/investors/annual_report.html` & `core/i18n.py`:** Giao diện BCTN sang trọng (kèm biểu đồ 5 năm gần nhất, thông điệp, linh vật năm và bộ chuyển năm cũ) hỗ trợ cả `VN` và `EN`.
6. **`investors/tests.py` & `core/tests.py`:** Kiểm thử tự sinh không trùng năm cũ, mặc định mở năm mới nhất, ẩn `Draft`, xem lại năm cũ giữ nguyên số liệu gốc, tải PDF `HTTP 200` và bản dịch `EN`.
