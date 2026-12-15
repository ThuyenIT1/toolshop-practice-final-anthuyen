import re
import pytest
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.contact_page import ContactPage

pytestmark = [pytest.mark.ui, pytest.mark.smoke]


def test_search_pliers_shows_matching_products(page: Page):
    """
    Mục tiêu: Kiểm tra chức năng tìm kiếm sản phẩm theo từ khóa.
    Điều kiện: Người dùng đang ở trang chủ Toolshop.
    Kết quả mong đợi: Mọi tên sản phẩm hiển thị đều chứa chữ 'pliers'.
    """
    home = HomePage(page)
    home.open()
    home.search("pliers")

    expect(home.search_completed).to_be_visible()
    titles = home.product_names.all_inner_texts()
    assert len(titles) > 0
    for title in titles:
        assert "pliers" in title.lower()


def test_product_add_claw_hammer_updates_cart_badge(page: Page):
    """
    Mục tiêu: Kiểm tra thêm sản phẩm vào giỏ hàng với số lượng cụ thể.
    Điều kiện: Sản phẩm 'Claw Hammer' hiển thị trên trang chủ.
    Kết quả mong đợi: Badge giỏ hàng trên menu hiển thị số lượng là 3.
    """
    home = HomePage(page)
    home.open()
    product = home.open_product("Claw Hammer")
    product.add_to_cart(quantity=3)

    expect(product.cart_quantity).to_have_text("3")


def test_login_invalid_account_shows_error_message(page: Page):
    """
    Mục tiêu: Kiểm tra hệ thống từ chối đăng nhập bằng tài khoản không tồn tại.
    Điều kiện: Nhập email chưa đăng ký để tránh làm khóa tài khoản mẫu của lớp.
    Kết quả mong đợi: Hiện 'Invalid email or password' và URL vẫn kết thúc bằng '/auth/login'.
    """
    login = LoginPage(page)
    login.open()
    login.login("khong_ton_tai_999@example.com", "MatKhauSai123!")

    expect(login.error).to_have_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r".*/auth/login$"))


def test_contact_empty_form_shows_required_errors(page: Page):
    """
    Mục tiêu: Kiểm tra validation khi gửi biểu mẫu liên hệ để trống.
    Điều kiện: Người dùng mở trang Contact và không nhập dữ liệu vào các trường.
    Kết quả mong đợi: Hiển thị thông báo 'Subject is required' và 'Message is required'.
    """
    contact = ContactPage(page)
    contact.open()
    contact.submit()

    expect(contact.errors).to_contain_text(["Subject is required", "Message is required"])