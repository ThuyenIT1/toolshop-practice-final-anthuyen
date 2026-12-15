# Báo cáo Lỗi Kiểm thử Hồi quy (BUGGY Environment)

- **Môi trường kiểm thử:** `https://with-bugs.practicesoftwaretesting.com` (API: `https://api-with-bugs.practicesoftwaretesting.com`)
- **Môi trường đối chiếu (Baseline):** `https://practicesoftwaretesting.com` (34/34 test PASS)
- **Tổng hợp kết quả chạy bộ 34 test trên BUGGY:** `11 failed, 22 passed, 1 error` $\rightarrow$ Phân loại được **7 lỗi nghiệp vụ thật** (gộp các test trùng nguyên nhân) và **2 trường hợp khác biệt môi trường**.

---

## BUG-001 - API tìm kiếm với từ khóa "wrench" trả về cả sản phẩm không liên quan

- **Feature:** Product Search API
- **Environment:** `https://api-with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Gửi yêu cầu `GET /products/search?q=wrench`.
  2. Kiểm tra danh sách tên sản phẩm trong mảng `data` trả về.
- **Expected:** Mọi sản phẩm trả về đều có tên chứa từ khóa `"wrench"`.
- **Actual:** API trả về cả các sản phẩm không phải cờ lê (`['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw']`).
- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Evidence:** `docs/screenshots/BUG-001.png`, artifact `report-buggy`
- **Notes:** Lỗi lọc dữ liệu ở tầng API backend.

---

## BUG-002 - API đăng ký tài khoản làm lộ trường `password` trong JSON phản hồi

- **Feature:** User Registration API
- **Environment:** `https://api-with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Gửi yêu cầu `POST /users/register` với thông tin đăng ký người dùng hợp lệ.
  2. Kiểm tra các trường dữ liệu trong JSON phản hồi HTTP `201 Created`.
- **Expected:** Đối tượng JSON trả về không được chứa trường `password`.
- **Actual:** Phản hồi trả về lộ trường `password` dưới dạng chuỗi băm SHA-256 (`'7a9a9ee72319c66560ea30e8d31b8def2d936d21d77cc6de9c5dcb5db8e52fdd'`).
- **Detected by:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- **Evidence:** `docs/screenshots/BUG-002.png`, artifact `report-buggy`
- **Notes:** Vi phạm quy chuẩn bảo mật dữ liệu người dùng.

---

## BUG-003 - Thành tiền từng dòng trong giỏ hàng hiển thị `$0.00`

- **Feature:** Shopping Cart
- **Environment:** `https://with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Mở sản phẩm `"Pliers"` (đơn giá `$12.01`).
  2. Chọn số lượng `2`, nhấn `"Add to cart"`.
  3. Mở trang giỏ hàng (`/#/checkout`).
- **Expected:** Thành tiền dòng sản phẩm hiển thị `$24.02` (`12.01 × 2`).
- **Actual:** Thành tiền dòng sản phẩm hiển thị `$0.00` (`Obtained: 0.0`, `Expected: 24.02`).
- **Detected by:** `tests/ui/test_ui_features.py::test_cart_line_total_equals_unit_price_times_quantity`
- **Evidence:** `docs/screenshots/BUG-003.png`, trace in artifact `report-buggy`
- **Notes:** Hai kịch bản BDD trong `tests/bdd/test_cart_total.py` (`[Pliers-2]` và `[Bolt Cutters-3]`) cũng đỏ vì cùng lỗi này; chỉ tính 1 lỗi.

---

## BUG-004 - Thanh trượt giá tối đa không lọc bỏ các sản phẩm vượt mức giá đã chọn

- **Feature:** Price Range Filter (Slider)
- **Environment:** `https://with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Mở trang chủ (`/#/`).
  2. Focus vào nút trượt giá tối đa (`ngx-slider-max`) và nhấn phím `PageDown` 4 lần để hạ giá trần xuống `20`.
  3. Kiểm tra giá của toàn bộ sản phẩm hiển thị trên lưới.
- **Expected:** Thanh trượt hiển thị giá trị `20` và mọi sản phẩm hiển thị đều có giá $\le \$20.00$.
- **Actual:** Lưới sản phẩm vẫn hiển thị cả sản phẩm giá `$48.41` (`[14.15, 12.01, 48.41, 14.24, 9.17, 13.41, ...]`).
- **Detected by:** `tests/ui/test_ui_features.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Evidence:** `docs/screenshots/BUG-004.png`, trace in artifact `report-buggy`
- **Notes:** Chức năng lọc khoảng giá hoạt động sai trên phiên bản BUGGY.

---

## BUG-005 - Không hiển thị thông báo `There are no products found.` khi danh sách sản phẩm rỗng

- **Feature:** Product Search & Empty State
- **Environment:** `https://with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Mở trang chủ (`/#/`).
  2. Nhập từ khóa không tồn tại `"xyznonexistent999"` vào ô tìm kiếm và nhấn nút tìm kiếm.
- **Expected:** Hiển thị phần tử `data-test="no-results"` với nội dung `"There are no products found."`.
- **Actual:** Không tìm thấy phần tử `no-results` trên giao diện (`element(s) not found`).
- **Detected by:** `tests/ui/test_ui_features.py::test_search_non_existent_product_shows_no_results`
- **Evidence:** `docs/screenshots/BUG-005.png`, trace in artifact `report-buggy`
- **Notes:** Test mocking `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results` cũng đỏ vì cùng nguyên nhân; chỉ tính 1 lỗi.

---

## BUG-006 - Form đăng nhập không hiển thị thông báo lỗi bắt buộc nhập cho từng trường

- **Feature:** Authentication (Login Validation)
- **Environment:** `https://with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Mở trang đăng nhập (`/#/auth/login`).
  2. Để trống cả hai ô Email và Password, nhấn nút `"Login"`.
- **Expected:** Hiển thị thông báo lỗi validation riêng cho từng trường (`get_by_test_id("email-error")` và `password-error`).
- **Actual:** Không xuất hiện phần tử `email-error` (`element(s) not found`), hệ thống chỉ hiển thị thông báo chung `"Invalid email or password"`.
- **Detected by:** `tests/ui/test_ui_features.py::test_login_empty_fields_shows_validation_errors`
- **Evidence:** `docs/screenshots/BUG-006.png`, trace in artifact `report-buggy`
- **Notes:** Sai quy tắc validation phía client so với đặc tả PROD.

---

## BUG-007 - Form Contact báo lỗi sai trường (`Subject is required`) khi đính kèm tệp không rỗng

- **Feature:** Contact Form (File Attachment)
- **Environment:** `https://with-bugs.practicesoftwaretesting.com` (green on PROD)
- **Steps to reproduce:**
  1. Mở trang liên hệ (`/#/contact`).
  2. Điền đầy đủ First name, Last name, Email, chọn Subject `"Webmaster"`, nhập Message hợp lệ.
  3. Đính kèm một tệp `.txt` có nội dung (không rỗng) và nhấn `"Send"`.
- **Expected:** Hệ thống từ chối tệp đính kèm và hiển thị đúng 1 thông báo lỗi `"File should be empty."`.
- **Actual:** Hệ thống hiển thị thông báo lỗi sai nghiệp vụ: `['Subject is required']` mặc dù đã chọn giá trị ở ô Subject.
- **Detected by:** `tests/ui/test_ui_features.py::test_contact_attachment_with_content_is_rejected`
- **Evidence:** `docs/screenshots/BUG-007.png`, trace in artifact `report-buggy`
- **Notes:** Lỗi xử lý trạng thái form khi tải tệp lên trên BUGGY.

---

## Bảng phân loại các test đỏ KHÔNG tính là lỗi (Khác biệt môi trường)

| Test Case | Trạng thái | Phân loại | Lý do loại trừ |
|---|---|---|---|
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` | ERROR (`404`) | Khác môi trường | Phiên bản BUGGY cũ chưa triển khai endpoint `POST /carts` (`404 Resource not found`). |
| `tests/ui/test_ui_features.py::test_logged_in_user_can_access_account_page` | FAILED | Khác môi trường | Phiên bản BUGGY lưu token đăng nhập ở `sessionStorage` thay vì `localStorage`, nên `storage_state` của Playwright không mang theo phiên đăng nhập sang context mới. |