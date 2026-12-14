import re

import allure
from playwright.sync_api import Page, expect

from admin_page import ADMIN_MENU, expect_sign_in_page, menu_link, session_expired


@allure.id("562")
@allure.title("TC-01 Signed-out visitor sees the sign-in page with Username, Password and Sign In")
def test_signed_out_visitor_sees_sign_in_page(page: Page):
    page.goto("/")
    expect_sign_in_page(page)


@allure.id("563")
@allure.title("TC-02 Site Owner sign-in shows Welcome back! and lands on /admin")
def test_sign_in_shows_welcome_and_admin(page: Page, sign_in):
    sign_in(page)
    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/admin/?(\?.*)?$"))


@allure.id("566")
@allure.title("TC-05 No error message or stuck loading screen after signing in")
def test_no_error_after_sign_in(page: Page, sign_in):
    sign_in(page)
    # The admin area loads instead of a loading screen.
    for name in ADMIN_MENU:
        expect(menu_link(page, name)).to_be_visible()
    # Checked as the admin area appears, while the sign-in's Welcome back! message is still
    # on screen: a message that is there now is one the user sees after signing in.
    with allure.step('No "Login failed" message'):
        expect(page.get_by_text("Login failed")).to_have_count(0, timeout=1000)
    with allure.step('No "Your session has expired" message'):
        expect(session_expired(page)).to_have_count(0, timeout=1000)
