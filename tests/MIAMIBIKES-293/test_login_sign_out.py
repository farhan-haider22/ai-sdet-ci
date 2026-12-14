"""MIAMIBIKES-293: Site Owner login, admin area and sign out on CRM.BIKE (read-only)."""

import re

import allure
from playwright.sync_api import Page, expect

from crm_login import (
    ADMIN_MENU,
    ADMIN_URL,
    expect_sign_in_page,
    open_sign_in,
    open_user_menu,
    sign_in,
    submit_login,
    check_admin_account,
    top_bar,
)


@allure.id("430")
@allure.title("TC-01 Signed-out visit shows the sign-in page")
def test_signed_out_visit_shows_sign_in_page(page: Page) -> None:
    open_sign_in(page)
    expect_sign_in_page(page)


@allure.id("431")
@allure.title("TC-02 Site Owner sign-in shows Welcome back! and opens /admin")
def test_sign_in_shows_welcome_and_opens_admin(page: Page) -> None:
    open_sign_in(page)
    submit_login(page)
    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible(timeout=30_000)
    check_admin_account(page)
    expect(page).to_have_url(ADMIN_URL)


@allure.id("432")
@allure.title("TC-03 Admin area shows Super Admin in the top bar and the four admin menu items")
def test_admin_area_top_bar_and_menu(page: Page) -> None:
    sign_in(page)
    expect(top_bar(page).get_by_text("Super Admin", exact=True)).to_be_visible()
    for name in ADMIN_MENU:
        expect(page.get_by_role("link", name=name, exact=True)).to_be_visible()


@allure.id("433")
@allure.title("TC-04 User menu shows the role Site Owner or Super Admin")
def test_user_menu_shows_admin_role(page: Page) -> None:
    sign_in(page)
    menu = open_user_menu(page)
    expect(menu.get_by_text(re.compile(r"^(Site Owner|Super Admin)$")).first).to_be_visible()


@allure.id("434")
@allure.title("TC-05 No error message and no stuck loading screen after sign-in")
def test_no_error_or_loading_after_sign_in(page: Page) -> None:
    open_sign_in(page)
    submit_login(page)
    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible(timeout=30_000)
    check_admin_account(page)
    expect(page.get_by_text("Login failed")).not_to_be_visible()
    expect(page.get_by_text("Your session has expired")).not_to_be_visible()
    expect(page.get_by_text("Verifying your access...")).not_to_be_visible(timeout=30_000)
    expect(page.get_by_role("link", name="Manage Companies")).to_be_visible()


@allure.id("435")
@allure.title("TC-06 User menu shows a Sign out option")
def test_user_menu_shows_sign_out(page: Page) -> None:
    sign_in(page)
    open_user_menu(page)
    expect(page.get_by_role("button", name="Sign out")).to_be_visible()


@allure.id("436")
@allure.title(
    "TC-07 Sign out returns to the sign-in page without admin menu, top bar or session-expired message"
)
def test_sign_out_returns_to_sign_in(page: Page) -> None:
    sign_in(page)
    open_user_menu(page)
    page.get_by_role("button", name="Sign out").click()
    expect_sign_in_page(page)
    for name in ADMIN_MENU:
        expect(page.get_by_role("link", name=name, exact=True)).to_have_count(0)
    expect(page.get_by_text("Super Admin", exact=True)).to_have_count(0)
    expect(page.get_by_text(re.compile("session (has )?expired", re.I))).not_to_be_visible()


@allure.id("437")
@allure.title("TC-08 Browser back after sign out does not reopen the admin area")
def test_back_after_sign_out_stays_signed_out(page: Page) -> None:
    sign_in(page)
    open_user_menu(page)
    page.get_by_role("button", name="Sign out").click()
    expect_sign_in_page(page)
    page.go_back()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible(timeout=15_000)
    expect(page.get_by_role("link", name="Manage Companies", exact=True)).to_have_count(0)


@allure.id("438")
@allure.title("TC-09 Reload keeps the Site Owner signed in on /admin")
def test_reload_keeps_admin_signed_in(page: Page) -> None:
    sign_in(page)
    page.reload()
    expect(page).to_have_url(ADMIN_URL)
    expect(page.get_by_role("link", name="Manage Companies", exact=True)).to_be_visible(timeout=30_000)
    expect(page.get_by_role("button", name="Sign In")).to_have_count(0)
