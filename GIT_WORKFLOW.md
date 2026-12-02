# Quy Trình Làm Việc Với Git (`BaoLong_Nhom2`)

Tài liệu này hướng dẫn quy trình sử dụng Git cho các thành viên trong nhóm nhằm đảm bảo nhánh `main` luôn ổn định, chỉ chứa code đã kiểm tra chuẩn.

---

## 1. Cấu trúc nhánh

- **`main`**: Nhánh chính thức, chỉ chứa code đã hoàn thiện và chạy ổn định. **Không push trực tiếp lên nhánh này.**
- **`develop`**: Nhánh phát triển chung của cả nhóm. Thành viên đẩy code mới và kiểm tra tích hợp tại đây trước khi đưa lên `main`.
- **`feature/<ten-chuc-nang>`** *(tùy chọn)*: Nhánh tách từ `develop` khi làm tính năng lớn để tránh ảnh hưởng người khác, làm xong sẽ gộp lại vào `develop`.

---

## 2. Thiết lập ban đầu cho thành viên

### Trường hợp 1: Chưa tải repo về máy
```powershell
git clone https://github.com/dongocphat007-ctrl/BaoLong_Nhom2.git
cd BaoLong_Nhom2
git checkout develop
```

### Trường hợp 2: Đã có repo trên máy từ trước
```powershell
git fetch origin
git checkout develop
git pull origin develop
```

Kiểm tra mình đang đứng đúng nhánh `develop`:
```powershell
git branch
```
*(Nhánh có dấu `*` ở đầu phải là `develop`.)*

---

## 3. Quy trình đẩy code hằng ngày lên `develop`

1. **Cập nhật code mới nhất trước khi làm việc (hoặc trước khi push):**
   ```powershell
   git checkout develop
   git pull origin develop
   ```
2. **Kiểm tra trạng thái các file đã sửa:**
   ```powershell
   git status
   ```
3. **Đưa file vào hàng chờ và commit:**
   ```powershell
   git add .
   git commit -m "Mô tả ngắn gọn thay đổi đã làm"
   ```
4. **Đẩy code lên nhánh `develop` trên GitHub:**
   ```powershell
   git push origin develop
   ```

> **Lưu ý khi dùng nhánh phụ `feature/...` (nếu nhóm áp dụng):**
> ```powershell
> git checkout develop
> git pull origin develop
> git checkout -b feature/ten-chuc-nang
> # ... code, add, commit ...
> git push -u origin feature/ten-chuc-nang
> ```
> Sau đó tạo **Pull Request** trên GitHub từ `feature/ten-chuc-nang` vào `develop`.

---

## 4. Xử lý khi bị xung đột (Merge Conflict)

Nếu khi `git pull origin develop` báo `CONFLICT`:

1. Mở file bị báo conflict trong editor (ví dụ VS Code).
2. Chọn giữ phần code đúng giữa các dấu `<<<<<<<`, `=======`, `>>>>>>>` và xóa các dòng đánh dấu conflict đó đi.
3. Lưu file lại, rồi chạy:
   ```powershell
   git add .
   git commit -m "resolve conflict"
   git push origin develop
   ```

---

## 5. Đưa code chuẩn từ `develop` lên `main`

Khi code trên `develop` đã được kiểm tra kỹ và chạy ổn định:

### Cách 1: Dùng Pull Request trên GitHub (khuyên dùng)
1. Truy cập repo trên GitHub → chọn tab **Pull requests**.
2. Bấm **New pull request**.
3. Chọn **base:** `main` ← **compare:** `develop`.
4. Kiểm tra lại các thay đổi, bấm **Create pull request**.
5. Sau khi duyệt xong, bấm **Merge pull request** để gộp vào `main`.

### Cách 2: Thực hiện bằng dòng lệnh Git
```powershell
git checkout main
git pull origin main
git merge develop
git push origin main
git checkout develop
```

---

## 6. Thiết lập bảo vệ nhánh `main` trên GitHub

Để tránh thành viên vô tình `git push` trực tiếp vào `main`:

1. Mở repo trên GitHub → **Settings** → **Branches** (hoặc **Rules** → **Rulesets**).
2. Chọn **Add branch protection rule** (hoặc **New branch ruleset**).
3. Ở mục **Branch name pattern**, nhập `main`.
4. Bật **Require a pull request before merging** (có thể bật thêm **Require approvals** để bắt buộc có người duyệt trước khi gộp).
5. Bấm **Create** / **Save changes** để lưu.

---

## 7. Lưu ý khác

- Nếu tạo file văn bản (`.md`, `.txt`, ...) bằng PowerShell, nên thêm `-Encoding utf8` (ví dụ: `Set-Content -Path file.md -Value "nội dung" -Encoding utf8`) để tránh lỗi định dạng UTF-16 khiến Git hiểu nhầm là file nhị phân (binary).
- Luôn kiểm tra kỹ các file nhạy cảm (`.env`, khóa API, `db.sqlite3`, `__pycache__/`, `venv/`) và cấu hình trong `.gitignore` trước khi `git add .`.

