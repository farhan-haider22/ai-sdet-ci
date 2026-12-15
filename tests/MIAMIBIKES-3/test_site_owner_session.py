"""Site Owner (Super Admin) signs in, opens the admin area and signs out."""

import re

import allure
from playwright.sync_api import Page
from playwright.sync_api import expect

USER_MENU = re.compile("Hi, Super")
GREETING = re.compile(r"Good (morning|afternoon|evening), Super")


@allure.id("603")
@allure.title("TC-01 Site Owner signs in and sees Welcome back! on /admin")
def test_site_owner_signs_in(page: Page, sign_in) -> None:
    sign_in(page)

    expect(page.get_by_text("Welcome back!", exact=True)).to_be_visible()
    expect(page).to_have_url("/admin")


@allure.id("604")
@allure.title("TC-02 Signed-in Site Owner can open the admin area")
def test_site_owner_opens_admin_area(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")

    expect(signed_in_page).to_have_url("/admin")
    expect(signed_in_page.get_by_role("heading", name=GREETING)).to_be_visible()
    for link in ("Dashboard", "Manage Companies", "User Management", "Disputes"):
        expect(signed_in_page.get_by_role("link", name=link)).to_be_visible()


@allure.id("605")
@allure.title("TC-03 Site Owner signs out from the admin area")
def test_site_owner_signs_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.get_by_role("button", name=USER_MENU).click()
    signed_in_page.get_by_role("button", name="Sign out").click()

    expect(signed_in_page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(signed_in_page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(signed_in_page.get_by_role("button", name="Sign In")).to_be_visible()
    expect(signed_in_page.get_by_role("heading", name=GREETING)).to_have_count(0)
