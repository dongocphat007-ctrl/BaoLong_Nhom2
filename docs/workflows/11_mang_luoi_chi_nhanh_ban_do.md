# WF-11: Mạng Lưới Chi Nhánh Toàn Quốc (25 Tỉnh / 49 Đơn Vị) & Bản Đồ Google Maps

- **App:** `network` | **Trạng thái:** Đã triển khai
- **URL chính:** `/mang-luoi/` (`network:list`), `GET /mang-luoi/api/wards/?province=<id>` (`network:wards_api`)
- **Thành phần nguồn:** `network/models.py` (`Province`, `Ward`, `Branch`), `network/views.py` (`network_list`, `wards_api`), `templates/network/network_list.html`, `static/js/main.js`, `core/management/commands/seed_baolong.py`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    OPEN["Người dùng mở /mang-luoi/"] --> PRV["network_list lấy đúng 25 Tỉnh/Thành phố có Branch (Province.objects.filter(branches__isnull=False).distinct())"]
    PRV --> MAP["Hiển thị Google Maps iframe (#bl-network-map) tại Trụ sở chính hoặc chi nhánh đầu tiên khớp lọc"]
    PRV --> SEL["Người dùng chọn 1 Tỉnh/Thành phố (ví dụ: Thành phố Hà Nội)"]
    SEL --> AJAX["JS main.js gọi GET /mang-luoi/api/wards/?province=<id>"]
    AJAX --> JSON["wards_api trả danh sách Xã/Phường JSON (đã dịch nếu lang='en') -> nạp vào dropdown Xã/Phường"]
    JSON --> SUB["Chọn Xã/Phường (ví dụ: Phường Cửa Nam) -> bấm Tìm kiếm"]
    SUB --> FIL{"Có chi nhánh khớp?"}
    FIL -- "Có (ví dụ 5 chi nhánh Hà Nội tại 49 Ngô Quyền)" --> CARDS["Cập nhật danh sách thẻ chi nhánh + nút Xem trên bản đồ đổi tọa độ iframe ngay tại trang"]
    FIL -- "Không (ví dụ tổ hợp 0 chi nhánh)" --> EMPTY["Hiện thông báo alert-error gọn gàng, không crash trang"]
```

## 2. Điểm Khớp Kiểm Thử Với Website Chính
- **Tách biệt 25 Tỉnh Mạng lưới vs 34 Tỉnh Đại lý:** DB lưu đủ 34 tỉnh cho Đại lý, còn trang Mạng lưới lọc đúng 25 tỉnh có đơn vị thành viên (`49` chi nhánh gồm Trụ sở chính `185 Điện Biên Phủ`, Hotline `1900 545517` và `5` đơn vị tại `49 Ngô Quyền, Phường Cửa Nam, Thành phố Hà Nội`).
- **Không lỗi Console `401`:** Bản đồ Google Maps dùng embed chuẩn (`maps.google.com/maps?q=...&output=embed`), không gọi dịch vụ bên thứ ba `ip-api.io`.
