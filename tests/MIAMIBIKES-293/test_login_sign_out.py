"""MIAMIBIKES-293: the Site Owner signs in, sees the admin area and signs out."""

import re

import allure
from playwright.sync_api import Locator
from playwright.sync_api import Page
from playwright.sync_api import expect

GREETING = re.compile(r"^Good (morning|afternoon|evening), Super")
ROLE = re.compile(r"^(Super Admin|Site Owner)$")
MENU = ("Dashboard", "Manage Companies", "User Management", "Disputes")
LOAD_TIMEOUT_MS = 30_000


def greeting(page: Page) -> Locator:
    return page.get_by_role("heading", level=1, name=GREETING)


def user_menu(page: Page) -> Locator:
    return page.locator("header").get_by_role("button", name="Hi, Super")


def sign_out_option(page: Page) -> Locator:
    return page.get_by_role("button", name="Sign out", exact=True)


def open_admin(page: Page) -> None:
    page.goto("/admin")
    expect(greeting(page)).to_be_visible(timeout=LOAD_TIMEOUT_MS)


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_role("textbox", name="Username")).to_be_visible(timeout=LOAD_TIMEOUT_MS)
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In", exact=True)).to_be_visible()


@allure.id("595")
@allure.title("TC-01 Signed-out visitor sees the sign-in page with Username, Password and Sign In")
def test_signed_out_visitor_sees_sign_in_page(page: Page) -> None:
    page.goto("/")
    expect_sign_in_form(page)


@allure.id("596")
@allure.title("TC-02 Signing in as the Site Owner shows Welcome back! and opens /admin")
def test_sign_in_shows_welcome_and_opens_admin(page: Page, sign_in) -> None:
    sign_in(page)
    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible()
    expect(page).to_have_url("/admin")


@allure.id("597")
@allure.title("TC-03 Admin area shows Super Admin in the top bar and the four main menu items")
def test_admin_area_shows_role_and_menu(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    # The sidebar shows the role too: only the header is the top bar.
    expect(signed_in_page.locator("header").get_by_text(ROLE)).to_be_visible()
    for name in MENU:
        expect(signed_in_page.get_by_role("link", name=name, exact=True)).to_be_visible()


@allure.id("598")
@allure.title("TC-04 After signing in there is no error message and no stuck loading screen")
def test_no_error_or_stuck_loading_after_sign_in(page: Page, sign_in) -> None:
    sign_in(page)
    expect(greeting(page)).to_be_visible(timeout=LOAD_TIMEOUT_MS)
    for name in MENU:
        expect(page.get_by_role("link", name=name, exact=True)).to_be_visible()
    expect(page.get_by_text("Login failed")).to_have_count(0)
    expect(page.get_by_text("Your session has expired")).to_have_count(0)


@allure.id("599")
@allure.title("TC-05 Clicking the name at the top right shows a Sign out option")
def test_user_menu_shows_sign_out(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    expect(sign_out_option(signed_in_page)).to_have_count(0)
    user_menu(signed_in_page).click()
    expect(sign_out_option(signed_in_page)).to_be_visible()


@allure.id("600")
@allure.title("TC-06 Clicking Sign out returns to the sign-in page")
def test_sign_out_returns_to_sign_in_page(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    user_menu(signed_in_page).click()
    sign_out_option(signed_in_page).click()
    expect_sign_in_form(signed_in_page)
    signed_in_page.reload()
    expect_sign_in_form(signed_in_page)


@allure.id("601")
@allure.title("TC-07 Reloading the admin area keeps the user signed in")
def test_reload_keeps_user_signed_in(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.reload()
    expect(greeting(signed_in_page)).to_be_visible(timeout=LOAD_TIMEOUT_MS)
    expect(user_menu(signed_in_page)).to_be_visible()
    expect(signed_in_page.get_by_role("textbox", name="Username")).to_have_count(0)


@allure.id("602")
@allure.title("TC-08 A fresh browser context is not signed in")
def test_fresh_context_is_not_signed_in(page: Page) -> None:
    page.goto("/admin")
    expect_sign_in_form(page)
    expect(greeting(page)).to_have_count(0)
