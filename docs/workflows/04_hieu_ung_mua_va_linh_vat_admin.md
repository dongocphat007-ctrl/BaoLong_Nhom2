# WF-04: Điều Phối Hiệu Ứng Mùa & Diễu Hành Linh Vật Từ Django Admin

- **App:** `core` | **Trạng thái:** Đã triển khai
- **URL quản trị:** `/admin/core/seasonaltheme/`, `/admin/core/sitesetting/`, `/admin/core/seasonaltheme/<id>/activate/`, `/admin/core/seasonaltheme/restore-auto/`
- **Thành phần nguồn:** `core/models.py` (`SeasonalTheme`, `SiteSetting`), `core/theme.py` (`resolve_active_theme`, `resolve_zodiac_for_year`, `resolve_parade_sequence`, `resolve_season_artwork`), `core/admin.py`, `templates/admin/core/seasonaltheme/change_list.html`, `templates/base.html`, `static/js/seasonal_effects.js`, `static/js/parade_effects.js`

## 1. Sơ Đồ Luồng Xử Lý

```mermaid
flowchart TD
    A["Nhân viên vào Django Admin (/admin/core/seasonaltheme/)"] --> ACT{"Chọn chế độ điều phối"}
    ACT -- "Bấm Phát ngay (1-click / Bulk Action)" --> FORCE["Đặt force_active=True cho mùa chọn, theme_mode='auto'"]
    ACT -- "Bấm Khôi phục Lịch tự động" --> AUTO["Đặt force_active=False toàn bộ, chạy theo ngày/tháng"]
    ACT -- "Chỉnh trong SiteSetting" --> SET["Chọn mode: auto / manual / standard & bật/tắt diễu hành"]

    REQ["Khách truy cập bất kỳ trang nào trên website"] --> IG["Bỏ qua hoàn toàn query ?preview_theme= / ?preview_zodiac= ngoài web"]
    IG --> RES["resolve_active_theme(request, SiteSetting, today)"]
    RES --> C1{"SiteSetting.theme_mode?"}
    C1 -- "standard" --> STD["Dùng giao diện chuẩn BCTN 2025"]
    C1 -- "manual" --> MAN["Dùng manual_theme cố định"]
    C1 -- "auto" --> CHK{"Có theme force_active=True?"}
    CHK -- "Có" --> FTH["Dùng theme đang ép phát"]
    CHK -- "Không" --> SCH["So ngày hiện tại với schedule_window (hỗ trợ vắt qua năm 16/11->14/01)"]

    FTH & SCH & MAN & STD --> PAR["resolve_parade_sequence(): Hồi 1 Linh vật Năm + Hồi 2 Nhân vật Mùa"]
    PAR --> FE["Render hiệu ứng Canvas hạt nền + biểu diễn diễu hành 1 lần/phiên (nhấn medallion để diễn lại)"]
```

## 2. Quy Tắc Kiểm Soát Quyền & Trải Nghiệm
- **Chỉ Admin mới đổi được giao diện/linh vật:** Người dùng ngoài website (kể cả Admin đang mở ngoài frontend hoặc truyền `?preview_theme=summer_sun`) hoàn toàn không thể tự đổi mùa hay linh vật; không còn thanh dock đổi mùa `#bl-season-dock` ngoài giao diện công khai.
- **Tự tính Con giáp theo năm:** `resolve_zodiac_for_year(year)` tính chuẩn chu kỳ 12 con giáp (`(year - 4) % 12`: `2026` → Ngựa Bính Ngọ), sau Hồi 1 chạy nối tiếp sang Hồi 2 theo mùa (Ông già Noel, Múa lân, Khinh khí cầu, Cá chép Trung thu, Pháo hoa, Tinh cầu).
- **Chống gây rối mắt:** Mặc định `parade_repeat_seconds = 0` kết hợp cờ session trình duyệt giúp diễu hành chỉ biểu diễn 1 lần mỗi phiên, có thể bấm vào khối medallion Hero để xem lại.
