import re

import allure
from playwright.sync_api import Page, expect


@allure.id("562")
@allure.title("TC-01 Signed-out visitor sees the sign-in page with Username, Password and Sign In")
def test_signed_out_visitor_sees_sign_in_page(page: Page):
    page.goto("/")
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()


@allure.id("563")
@allure.title("TC-02 Site Owner sign-in shows Welcome back! and lands on /admin")
def test_site_owner_sign_in_lands_on_admin(page: Page, sign_in):
    sign_in(page)
    notifications = page.get_by_role("region", name=re.compile(r"^Notifications"))
    expect(notifications.get_by_text("Welcome back!", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/admin/?$"))


@allure.id("565")
@allure.title("TC-04 No error message or stuck loading screen after signing in")
def test_no_error_or_stuck_loading_after_sign_in(page: Page, sign_in):
    sign_in(page)
    # Check while the sign-in's own "Welcome back!" toast is on screen, so an error toast
    # that is shown after sign-in and later closes itself is not missed.
    notifications = page.get_by_role("region", name=re.compile(r"^Notifications"))
    expect(notifications.get_by_text("Welcome back!", exact=True)).to_be_visible()
    expect(page.get_by_text(re.compile(r"Login failed", re.I))).to_have_count(0, timeout=2000)
    expect(page.get_by_text(re.compile(r"Your session has expired", re.I))).to_have_count(
        0, timeout=2000
    )
    # The admin menu showing means the page is not stuck on a loading screen.
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_visible()
