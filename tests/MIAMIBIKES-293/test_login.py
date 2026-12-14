import re
from collections.abc import Callable

import allure
from admin_page import SIDEBAR_LINKS
from admin_page import expect_sign_in_form
from admin_page import open_user_menu
from admin_page import sidebar
from admin_page import user_menu_button
from playwright.sync_api import BrowserContext
from playwright.sync_api import Page
from playwright.sync_api import expect


@allure.id("463")
@allure.title("TC-01 Sign-in page shows Username, Password and Sign In")
def test_sign_in_page_shows_form(page: Page) -> None:
    page.goto("/admin")
    expect_sign_in_form(page)


@allure.id("464")
@allure.title("TC-02 Site Owner signs in and lands in /admin with sidebar navigation")
def test_site_owner_lands_in_admin(page: Page, sign_in: Callable[[Page], None]) -> None:
    page.goto("/admin")
    sign_in(page)
    expect(page).to_have_url(re.compile(r"/admin"))
    expect(page.locator("header").get_by_text("Super Admin", exact=True).first).to_be_visible()
    for name in SIDEBAR_LINKS:
        expect(sidebar(page).get_by_role("link", name=name)).to_have_count(1)


@allure.id("465")
@allure.title("TC-03 Signed-in account is the Site Owner (Super Admin)")
def test_account_role_is_site_owner(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    open_user_menu(signed_in_page)
    expect(signed_in_page.get_by_text("Site Owner", exact=True).first).to_be_visible()
    expect(signed_in_page.get_by_text("This entrance is for platform administrators")).to_have_count(0)


@allure.id("466")
@allure.title("TC-04 No error is shown after sign-in and no section is stuck loading")
def test_no_error_or_loading_after_sign_in(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.wait_for_load_state("networkidle")
    expect(signed_in_page.locator("[data-type=error]")).to_have_count(0)
    expect(signed_in_page.get_by_role("status")).to_have_count(0)


@allure.id("470")
@allure.title("TC-08 Reload keeps the user signed in; a fresh browser must sign in")
def test_reload_keeps_session_fresh_context_does_not(
    signed_in_page: Page, new_context: Callable[..., BrowserContext]
) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.reload()
    expect(user_menu_button(signed_in_page)).to_have_count(1)
    fresh = new_context().new_page()
    fresh.goto("/admin")
    expect_sign_in_form(fresh)
