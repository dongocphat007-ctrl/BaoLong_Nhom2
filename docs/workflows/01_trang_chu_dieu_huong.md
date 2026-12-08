# WF-01: Trang Chủ, Điều Hướng Toàn Trang, Footer & Sitemap

- **App:** `core` | **Trạng thái:** Đã triển khai
- **URL chính:** `/` (`core:home`), `/sitemap/` (`core:sitemap`), `/favicon.ico` (`core:favicon`)
- **Thành phần nguồn:** `core/views.py` (`home`, `sitemap_view`), `core/models.py` (`BannerSlide`, `Award`, `QuickLink`, `SiteSetting`), `core/context_processors.py`, `templates/core/home.html`, `templates/core/sitemap.html`, `templates/includes/header.html`, `templates/includes/footer.html`, `templates/includes/floating_widgets.html`, `static/js/main.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    U["Người dùng truy cập / hoặc /sitemap/"] --> CP["Context Processor nạp SiteSetting, active_theme, current_lang, t"]
    CP --> R{"URL là / hay /sitemap/?"}
    R -- "/" --> HV["core.views.home truy vấn dữ liệu Trang chủ"]
    HV --> H1["BannerSlide đang bật (slides)"]
    HV --> H2["9 Sản phẩm nổi bật + 8 SP Cá nhân + 6 Nhóm Doanh nghiệp"]
    HV --> H3["Chứng nhận - Giải thưởng theo năm (awards, award_years)"]
    HV --> H4["5 Tin tức mới nhất (lead_news + side_news) & 4 QuickLink"]
    H1 & H2 & H3 & H4 --> TH["Render templates/core/home.html"]
    TH --> JS["JS main.js chạy Hero Slider, Tab SP, Sticky Nav & Mobile Drawer"]
    R -- "/sitemap/" --> TS["Render templates/core/sitemap.html (4 nhóm liên kết chính)"]
```

## 2. Chi Tiết Luồng & Thành Phần
1. **Header dùng chung (`header.html`):** Logo về `/`, ô tìm kiếm nhanh (`/tim-kiem/`), nút gọi nhanh Hotline `1900 545517` (`tel:`), bộ chuyển ngôn ngữ `VN`/`EN`, **11 mục menu chính** kèm menu con xổ xuống và ngăn kéo di động `#mobileMenu`.
2. **Trang chủ (`home.html`):**
   - Hero Split Stage kèm medallion 3D + Hero Banner Slider (`<` / `>` / chấm chỉ mục / tự chuyển 6,5 giây).
   - Thanh `#bl-floating-nav` theo dõi cuộn (`data-spy-link`) qua các phân đoạn: Tổng quan (KPI), Sản phẩm nổi bật, Bảo hiểm theo nhu cầu (chuyển 2 tab Doanh nghiệp / Cá nhân), Chứng nhận - Giải thưởng, Tin tức - Sự kiện, và 4 khối QuickLink hỗ trợ trước Footer.
3. **4 Nút nổi (`floating_widgets.html`):** Lên đầu trang (`.float-top`), Gọi Hotline `1900 545517`, Messenger (`m.me/...`) và Zalo OA (`zalo_oaid`).
4. **Footer (`footer.html`):** 4 cột liên kết (Giới thiệu `#about-1..6`, Sản phẩm & Bảo Tâm An, Nhà đầu tư `#section-1..#section-5`, Thông tin pháp lý `71GP/KDBH` & MXH), địa chỉ nhất quán `TP. Hồ Chí Minh`, số điện thoại chuẩn quốc tế `+84 28 3823 9219` (`tel:`), `mailto:` Email, không ký tự `/` dư thừa và dòng bản quyền cập nhật động theo năm hiện tại (`Copyright © {% now "Y" %} Bao Long Insurance`).
