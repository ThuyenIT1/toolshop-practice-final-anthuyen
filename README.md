![CI](https://github.com/ThuyenIT1/toolshop-practice-final-anthuyen/actions/workflows/ci.yml/badge.svg)

## Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

## Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)# toolshop-automation-anthuyen

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_invalid_email_shows_error` | Gemini | Sinh test điền form Contact với email `invalid-email` và kiểm tra `expect(contact.errors.first).to_be_visible()` | Assertion viết lỏng: chỉ kiểm tra phần tử lỗi đầu tiên hiển thị, không xác định lỗi thuộc trường nào và không kiểm tra đúng nội dung chữ | Thêm locator `email_error = page.get_by_test_id("email-error")` vào `ContactPage` và đổi sang `expect(contact.email_error).to_have_text("Email format is invalid")` | `fb5964d` |
| TC-08 | Bộ lọc giá (Thanh trượt) | Lọc sản phẩm theo mức giá tối đa bằng thanh trượt | 1. Mở trang chủ<br>2. Nhấn `PageDown` 4 lần trên nút trượt giá tối đa | Giá tối đa `$20` | Thanh trượt hiển thị `20` và mọi sản phẩm hiển thị có giá $\le \$20$ |
| TC-09 | Phân trang | Chuyển sang trang danh sách sản phẩm tiếp theo | 1. Mở trang chủ<br>2. Nhấn nút chuyển trang tiếp theo (`Next`) | Trang 2 | Danh sách sản phẩm cập nhật sang trang mới, khác trang 1 |
| TC-10 | Liên hệ (Tải tệp lên) | Kiểm tra quy tắc chỉ chấp nhận tệp đính kèm rỗng | 1. Mở `/contact` và điền đủ thông tin hợp lệ<br>2. Đính kèm tệp `.txt` có nội dung và nhấn Send | `note.txt` (không rỗng) | Hiển thị đúng 1 thông báo lỗi: `File should be empty.` |
| TC-11 | Điều hướng (Tab mới) | Kiểm tra liên kết GitHub dưới chân trang mở tab mới | 1. Mở trang chủ<br>2. Nhấn vào liên kết `GitHub` ở footer | Footer link | Mở tab trình duyệt mới trỏ tới GitHub Toolshop, tab cũ vẫn giữ nguyên trang shop |

## Cấu hình chạy song song (Parallel Execution)

| Môi trường | Cấu hình | Lý do lựa chọn |
|---|---|---|
| Máy cá nhân | `pytest -n 4` | Tăng tốc độ chạy gấp ~2 lần mà không làm quá tải site công khai (tránh `-n auto` gây `Page.goto: Timeout`) |
| CI – Job `test` (PROD) | `-n 2 --reruns 1` | Runner GitHub có 2 CPU cores; `--reruns 1` giúp vượt qua nhiễu mạng tạm thời, nếu lỗi thật vẫn đỏ cả 2 lần |
| CI – Job `buggy` | `-n 2` (không rerun) | Lỗi nghiệp vụ thật trên bản BUGGY là cố định nên không cần chạy lại |