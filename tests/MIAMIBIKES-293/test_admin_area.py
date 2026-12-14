import re

import allure
from playwright.sync_api import Page, expect

ADMIN_MENU = ["Dashboard", "Manage Companies", "User Management", "Disputes"]


@allure.id("564")
@allure.title("TC-03 Admin area shows Super Admin in the top bar and the four admin menu items")
def test_admin_area_top_bar_and_menu(signed_in_page: Page):
    page = signed_in_page
    page.goto("/admin")
    header = page.locator("header")
    # Test notes: "Site Owner" and "Super Admin" mean the same role.
    expect(header.get_by_text(re.compile(r"^(Super Admin|Site Owner)$")).first).to_be_visible()
    for name in ADMIN_MENU:
        expect(page.get_by_role("link", name=name, exact=True)).to_be_visible()


@allure.id("566")
@allure.title("TC-05 User menu at the top right offers Sign out")
def test_user_menu_offers_sign_out(signed_in_page: Page):
    page = signed_in_page
    page.goto("/admin")
    page.locator("header").get_by_role("button", name=re.compile(r"Hi,")).click()
    expect(page.get_by_role("button", name="Sign out", exact=True)).to_be_visible()


@allure.id("569")
@allure.title("TC-08 Reload keeps the Site Owner signed in on /admin")
def test_reload_keeps_site_owner_signed_in(signed_in_page: Page):
    page = signed_in_page
    page.goto("/admin")
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_visible()
    page.reload()
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_visible()
    expect(page.get_by_role("textbox", name="Username")).to_have_count(0)
