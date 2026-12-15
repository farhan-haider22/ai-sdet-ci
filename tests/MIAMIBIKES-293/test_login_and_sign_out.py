import re
from collections.abc import Callable

import allure
from playwright.sync_api import BrowserContext, Page, expect

GREETING = re.compile(r"Good (morning|afternoon|evening), Super")
MENU_LINKS = ("Dashboard", "Manage Companies", "User Management", "Disputes")


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()


def open_admin(page: Page) -> None:
    page.goto("/admin")
    expect(page.get_by_role("heading", name=GREETING)).to_be_visible()


def open_user_menu(page: Page) -> None:
    page.get_by_role("button", name=re.compile("Hi, Super")).click()


@allure.id("595")
@allure.title("TC-01 Signed-out visitor sees the sign-in page with Username, Password and Sign In")
def test_signed_out_visitor_sees_sign_in_page(page: Page) -> None:
    page.goto("/login")
    expect_sign_in_form(page)


@allure.id("596")
@allure.title("TC-02 Signing in as the Site Owner shows Welcome back! and opens /admin")
def test_sign_in_shows_welcome_and_opens_admin(page: Page, sign_in: Callable[[Page], None]) -> None:
    sign_in(page)
    expect(page).to_have_url("/admin")
    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible()


@allure.id("597")
@allure.title("TC-03 Admin area shows Super Admin in the top bar and the four main menu items")
def test_admin_shows_super_admin_and_main_menu(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    expect(signed_in_page.get_by_text("Super Admin").first).to_be_visible()
    for name in MENU_LINKS:
        expect(signed_in_page.get_by_role("link", name=name, exact=True)).to_be_visible()


@allure.id("598")
@allure.title("TC-04 After signing in there is no error message and no stuck loading screen")
def test_no_error_message_after_sign_in(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    expect(signed_in_page.get_by_text("Login failed")).to_have_count(0)
    expect(signed_in_page.get_by_text("Your session has expired")).to_have_count(0)


@allure.id("599")
@allure.title("TC-05 Clicking the name at the top right shows a Sign out option")
def test_user_menu_shows_sign_out(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    open_user_menu(signed_in_page)
    expect(signed_in_page.get_by_role("button", name="Sign out")).to_be_visible()


@allure.id("600")
@allure.title("TC-06 Clicking Sign out returns to the sign-in page")
def test_sign_out_returns_to_sign_in_page(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    open_user_menu(signed_in_page)
    signed_in_page.get_by_role("button", name="Sign out").click()
    expect_sign_in_form(signed_in_page)
    expect(signed_in_page).to_have_url("/admin")


@allure.id("601")
@allure.title("TC-07 Reloading the admin area keeps the user signed in")
def test_reload_keeps_user_signed_in(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.reload()
    expect(signed_in_page.get_by_role("heading", name=GREETING)).to_be_visible()


@allure.id("602")
@allure.title("TC-08 A fresh browser context is not signed in")
def test_fresh_context_is_not_signed_in(new_context: Callable[..., BrowserContext]) -> None:
    page = new_context().new_page()
    page.goto("/admin")
    expect_sign_in_form(page)
    expect(page.get_by_role("heading", name=GREETING)).to_have_count(0)
