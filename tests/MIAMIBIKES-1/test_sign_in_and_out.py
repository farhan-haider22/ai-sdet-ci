"""MIAMIBIKES-1: the Site Owner signs in to CRM.BIKE, opens the admin area and signs out."""

import re
from collections.abc import Callable

import allure
from playwright.sync_api import BrowserContext
from playwright.sync_api import Page
from playwright.sync_api import expect

SIDEBAR_LINKS = ("Dashboard", "Manage Companies", "User Management", "Disputes")
LOGOUT_URL = "**/user/v2/logout/"


def open_admin(page: Page) -> None:
    page.goto("/admin")
    page.wait_for_load_state("networkidle")
    expect(page.get_by_role("button", name="Hi,")).to_be_visible()


def sign_out(page: Page) -> None:
    page.get_by_role("button", name="Hi,").click()
    page.get_by_role("button", name="Sign out").click()


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_label("Username", exact=True)).to_have_count(1)
    expect(page.get_by_label("Password", exact=True)).to_have_count(1)
    expect(page.get_by_role("button", name="Sign In")).to_have_count(1)


def expect_no_admin_chrome(page: Page) -> None:
    expect(page.locator("[data-sidebar=sidebar]")).to_have_count(0)
    expect(page.get_by_role("button", name="Hi,")).to_have_count(0)


@allure.id("496")
@allure.title("TC-01 Sign-in page shows Username, Password and Sign In")
def test_sign_in_page_shows_form(page: Page) -> None:
    page.goto("/")
    expect_sign_in_form(page)


@allure.id("497")
@allure.title("TC-02 Site Owner signs in and lands in /admin with sidebar navigation")
def test_site_owner_lands_in_admin(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    expect(signed_in_page).to_have_url(re.compile(r"/admin"))
    expect(signed_in_page.locator("header").get_by_text("Super Admin").first).to_be_visible()
    sidebar = signed_in_page.locator("[data-sidebar=sidebar]")
    for name in SIDEBAR_LINKS:
        expect(sidebar.get_by_role("link", name=name, exact=True)).to_have_count(1)


@allure.id("498")
@allure.title("TC-03 Signed-in account is the Site Owner (Super Admin)")
def test_account_role_is_site_owner(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.get_by_role("button", name="Hi,").click()
    role = signed_in_page.get_by_text("Site Owner").or_(signed_in_page.get_by_text("Super Admin"))
    expect(role.first).to_be_visible()


@allure.id("499")
@allure.title("TC-04 No error is shown after sign-in and no section is stuck loading")
def test_no_error_after_sign_in(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    expect(signed_in_page.locator("[data-type=error]")).to_have_count(0)
    expect(signed_in_page.get_by_text("Login failed")).to_have_count(0)
    expect(signed_in_page.get_by_text("Your session has expired")).to_have_count(0)
    expect(signed_in_page.get_by_role("status")).to_have_count(0)


@allure.id("500")
@allure.title("TC-05 User menu offers Sign out and signing out leaves the admin area")
def test_user_menu_offers_sign_out(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.get_by_role("button", name="Hi,").click()
    expect(signed_in_page.get_by_role("button", name="Sign out")).to_be_visible()
    signed_in_page.get_by_role("button", name="Sign out").click()
    expect_no_admin_chrome(signed_in_page)


@allure.id("501")
@allure.title("TC-06 After sign-out the sign-in page with Username and Password is shown again")
def test_sign_in_page_after_sign_out(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    sign_out(signed_in_page)
    expect_sign_in_form(signed_in_page)
    expect_no_admin_chrome(signed_in_page)
    expect(signed_in_page.get_by_text("session has expired")).to_have_count(0)


@allure.id("502")
@allure.title("TC-07 After sign-out the admin area cannot be reached by browser Back or direct URL")
def test_admin_unreachable_after_sign_out(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.locator("[data-sidebar=sidebar]").get_by_role(
        "link", name="Disputes", exact=True
    ).click()
    expect(signed_in_page).to_have_url(re.compile(r"/admin/.+"))
    sign_out(signed_in_page)
    # The form shows before the redirect to ?expired=1; Back must wait for it.
    expect(signed_in_page).to_have_url(re.compile(r"expired=1"))
    signed_in_page.go_back()
    expect_sign_in_form(signed_in_page)
    expect_no_admin_chrome(signed_in_page)
    signed_in_page.goto("/admin")
    expect_sign_in_form(signed_in_page)
    expect_no_admin_chrome(signed_in_page)


@allure.id("503")
@allure.title("TC-08 Reload keeps the user signed in; a fresh browser must sign in")
def test_reload_keeps_session_fresh_context_does_not(
    signed_in_page: Page, new_context: Callable[..., BrowserContext]
) -> None:
    open_admin(signed_in_page)
    signed_in_page.reload()
    expect(signed_in_page.get_by_role("button", name="Hi,")).to_be_visible()
    fresh = new_context().new_page()
    fresh.goto("/admin")
    expect_sign_in_form(fresh)
    expect_no_admin_chrome(fresh)


@allure.id("504")
@allure.title("TC-09 Sign-out ends the session on the server")
def test_sign_out_request_is_authorised(signed_in_page: Page) -> None:
    open_admin(signed_in_page)
    signed_in_page.get_by_role("button", name="Hi,").click()
    with signed_in_page.expect_response(LOGOUT_URL) as response_info:
        signed_in_page.get_by_role("button", name="Sign out").click()
    response = response_info.value
    assert "authorization" in response.request.all_headers()
    assert response.status != 401  # noqa: PLR2004
