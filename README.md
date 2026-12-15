# Toolshop Test Automation Framework

![CI](https://github.com/ThuyenIT1/toolshop-practice-final-anthuyen/actions/workflows/ci.yml/badge.svg)

Dự án kiểm thử tự động End-to-End (UI, API, Network Mocking, BDD) cho hệ thống thương mại điện tử **Practice Software Testing (Toolshop)** sử dụng **Python**, **Playwright** và **Pytest**, tích hợp quy trình CI/CD tự động trên GitHub Actions (Docker) và kiểm thử hồi quy phát hiện lỗi nghiệp vụ trên môi trường BUGGY.

---

## 1. Phân công công việc

| Thành viên | Tài khoản GitHub | Vai trò & Phần phụ trách |
|---|---|---|
| Văn An Thuyên | `@ThuyenIT1` | Thiết kế kiến trúc POM (`BasePage`, `pages/`), cấu hình fixture (`conftest.py`), xây dựng bộ 34 test UI/API/Network/BDD, thiết lập CI/CD Docker & BUGGY job, tổng hợp báo cáo 7 lỗi thật (`docs/BUG_REPORT.md`) và tài liệu |
| `<Tên Thành Viên 2>` | `@<username-thanh-vien-2>` | Review chéo Pull Request, phối hợp kiểm thử giao diện, rà soát quy chuẩn chất lượng mã nguồn và kiểm thử xác nhận lỗi trên BUGGY |

---

## 2. Hướng dẫn cài đặt và chạy kiểm thử

### 2.1. Yêu cầu môi trường & Cài đặt
* Python 3.12+ (khuyến nghị Python 3.13)
* Git

**Trên Windows (PowerShell):**
```powershell
git clone https://github.com/ThuyenIT1/toolshop-practice-final-anthuyen.git
cd toolshop-practice-final-anthuyen
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install
Copy-Item .env.example .env
```

**Trên macOS / Linux (Bash):**
```bash
git clone https://github.com/ThuyenIT1/toolshop-practice-final-anthuyen.git
cd toolshop-practice-final-anthuyen
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
cp .env.example .env
```

### 2.2. Chạy kiểm thử trên môi trường PROD (Mặc định)
```bash
# Chạy toàn bộ 34 test song song với 4 workers
pytest -n 4

# Chạy nhanh bộ Smoke test (các luồng cốt lõi)
pytest -m smoke

# Chạy phân loại theo từng nhóm test
pytest -m ui -n 4
pytest -m api -v
pytest -m bdd -v
```

### 2.3. Chạy kiểm thử hồi quy trên môi trường BUGGY
Hệ thống hỗ trợ chạy nguyên bộ test (không sửa code) trên môi trường `with-bugs` thông qua 3 biến môi trường (`BASE_URL`, `API_URL`, `ROUTE_PREFIX`):

**Trên Windows (PowerShell):**
```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

**Trên macOS / Linux (Bash):**
```bash
export BASE_URL=https://with-bugs.practicesoftwaretesting.com
export API_URL=https://api-with-bugs.practicesoftwaretesting.com
export ROUTE_PREFIX=/#
pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

---

## 3. Cấu hình chạy song song (Parallel Execution)

| Môi trường | Cấu hình | Lý do lựa chọn |
|---|---|---|
| Máy cá nhân | `pytest -n 4` | Tăng tốc độ chạy gấp ~2 lần so với tuần tự mà không làm quá tải site công khai (tránh `-n auto` mở quá nhiều trình duyệt gây `Page.goto: Timeout`) |
| CI – Job `test` (PROD) | `-n 2 --reruns 1` | Runner `ubuntu-latest` của GitHub Actions có 2 CPU cores; `--reruns 1` giúp vượt qua nhiễu mạng cục bộ nhất thời, nếu lỗi thật vẫn đỏ cả 2 lần |
| CI – Job `buggy` | `-n 2` (không rerun) | Lỗi nghiệp vụ thật trên bản BUGGY mang tính cố định nên không cần chạy lại |

---

## 4. Danh sách Test Case (34 Tests)

### 4.1. Kiểm thử Giao diện & Network Mocking (`tests/ui/`)

| ID | Chức năng | Tên Test & Mô tả | Các bước thực hiện | Input Data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-01 | Tìm kiếm (Smoke) | `test_search_pliers_shows_matching_products`<br>Tìm kiếm sản phẩm theo từ khóa | 1. Mở trang chủ<br>2. Nhập từ khóa vào ô tìm kiếm và nhấn Search | `pliers` | Mọi sản phẩm hiển thị đều chứa từ khóa `pliers` |
| TC-02 | Giỏ hàng (Smoke) | `test_product_add_claw_hammer_updates_cart_badge`<br>Thêm sản phẩm vào giỏ với số lượng cụ thể | 1. Mở trang chủ, chọn sản phẩm<br>2. Chọn số lượng và nhấn Add to cart | `Claw Hammer`, SL: `3` | Badge giỏ hàng hiển thị số lượng `3` |
| TC-03 | Xác thực (Smoke) | `test_login_invalid_account_shows_error_message`<br>Từ chối đăng nhập bằng tài khoản không tồn tại | 1. Mở trang `/auth/login`<br>2. Nhập email chưa đăng ký và mật khẩu sai | `khong_ton_tai_999@example.com` | Hiển thị lỗi `Invalid email or password`, giữ nguyên trang login |
| TC-04 | Liên hệ (Smoke) | `test_contact_empty_form_shows_required_errors`<br>Kiểm tra validation khi gửi form Contact rỗng | 1. Mở trang `/contact`<br>2. Để trống các trường và nhấn Send | Rỗng | Hiển thị lỗi `Subject is required` và `Message is required` |
| TC-05 | Tìm kiếm | `test_search_non_existent_product_shows_no_results`<br>Tìm kiếm từ khóa không tồn tại | 1. Mở trang chủ<br>2. Tìm kiếm chuỗi ký tự không có trong danh mục | `xyznonexistent123` | Hiển thị thông báo `There are no products found.` |
| TC-06 | Sắp xếp | `test_sort_products_by_price_ascending`<br>Sắp xếp danh sách sản phẩm theo giá tăng dần | 1. Mở trang chủ<br>2. Chọn bộ lọc sắp xếp `Price (Low - High)` | `price,asc` | Danh sách giá sản phẩm sắp xếp theo thứ tự tăng dần |
| TC-07 | Bộ lọc | `test_filter_by_hammer_category`<br>Lọc sản phẩm theo danh mục Hammer | 1. Mở trang chủ<br>2. Tích chọn checkbox danh mục `Hammer` | `Hammer` | Tất cả sản phẩm hiển thị đều thuộc nhóm Hammer |
| TC-08 | Bộ lọc (Thanh trượt) | `test_price_slider_max_20_shows_only_products_up_to_20`<br>Lọc sản phẩm theo mức giá tối đa bằng thanh trượt | 1. Mở trang chủ<br>2. Nhấn `PageDown` 4 lần trên nút trượt giá tối đa | Giá tối đa `$20` | Thanh trượt hiển thị `20` và mọi sản phẩm hiển thị có giá $\le \$20$ |
| TC-09 | Phân trang | `test_catalogue_next_page_shows_other_products`<br>Chuyển sang trang danh sách sản phẩm tiếp theo | 1. Mở trang chủ<br>2. Nhấn nút chuyển trang tiếp theo (`Next`) | Trang 2 | Danh sách sản phẩm cập nhật sang trang mới, khác trang 1 |
| TC-10 | Chi tiết sản phẩm | `test_product_detail_displays_correct_name_and_price`<br>Hiển thị đúng tên và giá tại trang chi tiết | 1. Mở trang chủ<br>2. Nhấn vào sản phẩm bất kỳ để mở trang chi tiết | Sản phẩm đầu tiên | Tên và đơn giá khớp với thông tin trên thẻ sản phẩm |
| TC-11 | Giỏ hàng | `test_cart_line_total_equals_unit_price_times_quantity`<br>Tính thành tiền từng dòng trong giỏ hàng | 1. Thêm sản phẩm vào giỏ với số lượng 2<br>2. Mở trang giỏ hàng | SL: `2` | Thành tiền từng dòng bằng `đơn giá × số lượng` |
| TC-12 | Tài khoản (`storage_state`) | `test_logged_in_user_can_access_account_page`<br>Tái sử dụng phiên đăng nhập qua `storage_state` | 1. Dùng fixture `logged_in_page`<br>2. Truy cập trang `/account` | Tài khoản `test_user` | Mở thẳng trang `My account` và hiển thị tên người dùng trên menu |
| TC-13 | Xác thực | `test_login_empty_fields_shows_validation_errors`<br>Báo lỗi bắt buộc nhập khi để trống form đăng nhập | 1. Mở trang `/auth/login`<br>2. Không nhập email/mật khẩu và nhấn Login | Rỗng | Hiển thị thông báo lỗi bắt buộc nhập cho Email và Password |
| TC-14 | Liên hệ | `test_contact_invalid_email_shows_error`<br>Kiểm tra định dạng email không hợp lệ ở form Contact | 1. Mở trang `/contact`<br>2. Nhập email sai định dạng và nhấn Send | `email-khong-hop-le` | Hiển thị lỗi `Email format is invalid` |
| TC-15 | Liên hệ (Tải tệp lên) | `test_contact_attachment_with_content_is_rejected`<br>Kiểm tra quy tắc chỉ chấp nhận tệp đính kèm rỗng | 1. Mở `/contact` và điền đủ thông tin hợp lệ<br>2. Đính kèm tệp `.txt` có nội dung và nhấn Send | `note.txt` (không rỗng) | Hiển thị đúng 1 thông báo lỗi: `File should be empty.` |
| TC-16 | Điều hướng (Tab mới) | `test_footer_github_link_opens_in_new_tab`<br>Kiểm tra liên kết GitHub dưới chân trang mở tab mới | 1. Mở trang chủ<br>2. Nhấn vào liên kết `GitHub` ở footer | Footer link | Mở tab trình duyệt mới trỏ tới GitHub Toolshop, tab cũ vẫn giữ nguyên trang shop |
| TC-17 | Route / Mocking | `test_home_without_images_still_lists_products`<br>Chặn tải toàn bộ tài nguyên hình ảnh | 1. Đăng ký `page.route` chặn ảnh (`.png`, `.jpg`, `.svg`...)<br>2. Mở trang chủ | Image abort | Có ít nhất 1 request ảnh bị chặn nhưng danh sách sản phẩm vẫn hiển thị |
| TC-18 | Route / Mocking | `test_home_with_empty_product_list_shows_no_results`<br>Giả lập API `/products` trả về danh sách rỗng | 1. Giả lập phản hồi `200 OK` với `EMPTY_PAGE`<br>2. Mở trang chủ | `EMPTY_PAGE` JSON | Hiển thị `There are no products found.` và số thẻ sản phẩm bằng `0` |
| TC-19 | Route / Mocking | `test_home_when_product_api_fails_page_stays_usable`<br>Giả lập API `/products` gặp lỗi máy chủ `500` | 1. Giả lập phản hồi `500 Internal Server Error`<br>2. Mở trang chủ | HTTP `500` | Trang không sập, thanh tìm kiếm & nút Search vẫn hiển thị |

### 4.2. Kiểm thử API (`tests/api/` – `APIRequestContext`)

| ID | Endpoint / Nhóm | Tên Test & Mô tả | Phương thức | Input Data | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-20 | Healthcheck (Smoke) | `test_status_endpoint_returns_toolshop`<br>Kiểm tra trạng thái hoạt động của API | `GET` | `/status` | Trả về HTTP `200 OK` và thông tin dịch vụ Toolshop |
| TC-21 | Products | `test_products_first_page_has_pagination_and_product_shape`<br>Kiểm tra cấu trúc JSON phân trang và kiểu dữ liệu sản phẩm | `GET` | `/products` | Trả về `200 OK`, đủ các trường phân trang và đúng kiểu dữ liệu từng sản phẩm |
| TC-22 – TC-25 | Search (Data-driven JSON) | `test_search_api_returns_only_matching_names`<br>Tìm kiếm qua API đọc từ `data/search_keywords.json` (4 từ khóa) | `GET` | `pliers`, `hammer`, `saw`, `wrench` | Trả về `200 OK`, mọi sản phẩm trả về đều chứa từ khóa tương ứng |
| TC-26 – TC-27 | Error Handling (`parametrize`) | `test_protected_or_missing_resource_returns_4xx`<br>Kiểm tra mã lỗi `4xx` khi truy cập trái phép hoặc sai đường dẫn | `GET` | `/users/me`, `/products/does-not-exist` | Trả về đúng mã lỗi `401` và `404` |
| TC-28 | Users | `test_register_empty_body_returns_422_with_field_errors`<br>Kiểm tra validation khi đăng ký với body rỗng | `POST` | `{}` | Trả về `422 Unprocessable Entity` kèm danh sách lỗi từng trường |
| TC-29 | Users (Security) | `test_register_response_does_not_expose_password`<br>Kiểm tra phản hồi tạo tài khoản không lộ trường `password` | `POST` | Dữ liệu user hợp lệ | Trả về `201 Created`, JSON phản hồi không chứa key `password` |
| TC-30 | Auth | `test_login_with_own_account_returns_bearer_token`<br>Đăng nhập lấy `Bearer token` từ tài khoản nhóm | `POST` | `test_user` | Trả về `200 OK`, `token_type == "bearer"` và `access_token` khác rỗng |
| TC-31 | Users (Auth Token) | `test_users_me_with_token_returns_own_profile`<br>Lấy thông tin hồ sơ cá nhân bằng `Bearer token` | `GET` | Header `Authorization` | Trả về `200 OK`, khớp email của tài khoản đã đăng nhập |
| TC-32 | Carts | `test_cart_add_product_quantity_two_is_stored`<br>Tạo giỏ hàng mới và thêm sản phẩm qua API | `POST` & `GET` | `quantity: 2` | Giỏ hàng lưu trữ chính xác sản phẩm và số lượng `2` |

### 4.3. Kiểm thử BDD (`tests/bdd/` – `pytest-bdd`)

| ID | Feature / Scenario | Tên Test & Mô tả | Kịch bản (`Examples`) | Kết quả mong đợi |
|---|---|---|---|---|
| TC-33 – TC-34 | `shopping.feature`<br>`Scenario Outline` | `test_cart_calculates_line_total_based_on_product_quantity`<br>Tìm sản phẩm, mở chi tiết, thêm vào giỏ và kiểm tra tổng tiền | 1. `Pliers` (SL: `2`)<br>2. `Bolt Cutters` (SL: `3`) | Giỏ hàng chứa đúng sản phẩm, thành tiền dòng và tổng tiền giỏ hàng chính xác |

---

## 5. Kết quả CI/CD, Trace Viewer & Báo cáo lỗi BUGGY

* **Báo cáo lỗi chi tiết trên môi trường BUGGY (7 lỗi nghiệp vụ thật kèm ảnh chụp bằng chứng):** Xem tại [`docs/BUG_REPORT.md`](docs/BUG_REPORT.md).

### Kết quả CI xanh trên 3 trình duyệt (Chromium, Firefox, WebKit)
![CI xanh](docs/screenshots/ci-green.png)

### Trace Viewer phân tích lỗi
![Trace Viewer](docs/screenshots/trace-viewer.png)

---

## 6. Sử dụng AI (AI Usage & Verification)

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_invalid_email_shows_error` | Gemini | Sinh test điền form Contact với email `invalid-email` và kiểm tra `expect(contact.errors.first).to_be_visible()` | Assertion viết lỏng: chỉ kiểm tra phần tử lỗi đầu tiên hiển thị, không xác định lỗi thuộc trường nào và không kiểm tra đúng nội dung chữ | Thêm locator `email_error = page.get_by_test_id("email-error")` vào `ContactPage` và đổi sang `expect(contact.email_error).to_have_text("Email format is invalid")` | `fb5964d` |