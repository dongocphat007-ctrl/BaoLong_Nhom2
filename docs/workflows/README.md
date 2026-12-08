# Thư Mục Workflow Chức Năng — Project Bảo Hiểm Bảo Long (`BaoLong_Nhom2`)

Tài liệu hóa đầy đủ luồng nghiệp vụ & xử lý kỹ thuật của toàn bộ **17 chức năng** trong project Django (`9` apps: `core`, `products`, `orders`, `claims`, `lookup`, `network`, `recruitment`, `investors`, `cms`), dựa trên mã nguồn thực tế của hệ thống.

## Danh Sách 17 Workflow Chức Năng

| Mã | Chức năng | App / Phân hệ | Tình trạng | Tệp Workflow |
| :---: | :--- | :--- | :---: | :--- |
| `WF-01` | Trang chủ, Điều hướng 11 Menu, Footer & Sitemap | `core` | Đã triển khai | [01_trang_chu_dieu_huong.md](./01_trang_chu_dieu_huong.md) |
| `WF-02` | Tìm kiếm Toàn cục đa phân hệ | `core` | Đã triển khai | [02_tim_kiem_toan_cuc.md](./02_tim_kiem_toan_cuc.md) |
| `WF-03` | Chuyển đổi Đa ngôn ngữ Song ngữ (`VN ↔ EN`) | `core` (`i18n`) | Đã triển khai | [03_da_ngon_ngu_song_ngu.md](./03_da_ngon_ngu_song_ngu.md) |
| `WF-04` | Điều phối Hiệu ứng Mùa & Diễu hành Linh vật (Admin) | `core` (`theme`) | Đã triển khai | [04_hieu_ung_mua_va_linh_vat_admin.md](./04_hieu_ung_mua_va_linh_vat_admin.md) |
| `WF-05` | Sản phẩm Bảo hiểm Cá nhân, Doanh nghiệp & Chi tiết | `products` | Đã triển khai | [05_san_pham_bao_hiem.md](./05_san_pham_bao_hiem.md) |
| `WF-06` | Kênh Môi trường mạng & Công bố Sản phẩm mới | `products` | Đã triển khai | [06_kenh_mang_va_cong_bo_san_pham.md](./06_kenh_mang_va_cong_bo_san_pham.md) |
| `WF-07` | Đăng ký Hợp đồng & Tính phí Trực tuyến Bảo Tâm An | `orders` | Đã triển khai | [07_bao_tam_an_dang_ky_tinh_phi.md](./07_bao_tam_an_dang_ky_tinh_phi.md) |
| `WF-08` | Tài khoản Khách hàng Bảo Tâm An & Bảo mật Phiên | `orders`, `settings` | Đã triển khai | [08_bao_tam_an_dang_nhap_va_phien.md](./08_bao_tam_an_dang_nhap_va_phien.md) |
| `WF-09` | Hướng dẫn Bồi thường, Biểu mẫu PDF/DOCX & Form Chống Spam | `claims` | Đã triển khai & Sửa lỗi | [09_boi_thuong_va_bieu_mau.md](./09_boi_thuong_va_bieu_mau.md) |
| `WF-10` | Cổng Tra cứu GCNBH, Thanh toán & Tiến độ BT | `lookup` | Đã triển khai | [10_cong_tra_cuu_va_thanh_toan.md](./10_cong_tra_cuu_va_thanh_toan.md) |
| `WF-11` | Mạng lưới 25 Tỉnh / 49 Chi nhánh & Bản đồ Maps | `network` | Đã triển khai | [11_mang_luoi_chi_nhanh_ban_do.md](./11_mang_luoi_chi_nhanh_ban_do.md) |
| `WF-12` | Tuyển dụng (5 vị trí 2026) & Nộp CV Trực tuyến `< 1MB` | `recruitment` | Đã triển khai | [12_tuyen_dung_va_nop_cv.md](./12_tuyen_dung_va_nop_cv.md) |
| `WF-13` | Kênh Đại lý & Đăng ký 34 Tỉnh/Thành → Phường/Xã | `recruitment` | Đã triển khai | [13_dai_ly_va_dang_ky_dai_ly.md](./13_dai_ly_va_dang_ky_dai_ly.md) |
| `WF-14` | Cổng Quan hệ Nhà đầu tư (5 mục, AJAX Năm & PDF) | `investors` | Đã triển khai | [14_nha_dau_tu_va_tai_lieu.md](./14_nha_dau_tu_va_tai_lieu.md) |
| `WF-15` | Giới thiệu Doanh nghiệp (`#about-1..6`) & Chính sách | `cms` | Đã triển khai | [15_gioi_thieu_va_chinh_sach.md](./15_gioi_thieu_va_chinh_sach.md) |
| `WF-16` | Tin tức - Sự kiện (4 mục) & Liên hệ Khách hàng | `cms` | Đã triển khai | [16_tin_tuc_va_lien_he.md](./16_tin_tuc_va_lien_he.md) |
| `WF-17` | Tự động Sinh & Công bố Báo cáo Thường niên Hằng năm | `investors` + `core` | Thiết kế Workflow | [17_ANNUAL_REPORT_WORKFLOW.md](./17_ANNUAL_REPORT_WORKFLOW.md) |
