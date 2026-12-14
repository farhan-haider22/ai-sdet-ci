import re
from collections.abc import Callable

import allure
from playwright.sync_api import Page
from playwright.sync_api import expect

SIDEBAR_LINKS = ("Dashboard", "Manage Companies", "User Management", "Disputes")


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_label("Username", exact=True)).to_have_count(1)
    expect(page.get_by_label("Password", exact=True)).to_have_count(1)
    expect(page.get_by_role("button", name="Sign In")).to_have_count(1)


@allure.id("529")
@allure.title("TC-01 The Site Owner (Super Admin) test account can sign in to CRM.BIKE")
def test_site_owner_can_sign_in(page: Page, sign_in: Callable[[Page], None]) -> None:
    page.goto("/admin")
    expect_sign_in_form(page)

    sign_in(page)

    expect(page.get_by_role("button", name="Hi,")).to_have_count(1)
    expect(page.get_by_label("Username", exact=True)).to_have_count(0)


@allure.id("530")
@allure.title("TC-02 After signing in, the Site Owner can open the admin area")
def test_site_owner_can_open_admin_area(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")

    expect(signed_in_page).to_have_url(re.compile(r"/admin"))
    sidebar = signed_in_page.locator("[data-sidebar=sidebar]")
    expect(sidebar).to_have_count(1)
    for name in SIDEBAR_LINKS:
        expect(sidebar.get_by_role("link", name=name, exact=True)).to_have_count(1)
    expect(signed_in_page.get_by_label("Username", exact=True)).to_have_count(0)


@allure.id("531")
@allure.title("TC-03 The Site Owner can sign out again from the admin area")
def test_site_owner_can_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.get_by_role("button", name="Hi,").click()
    signed_in_page.get_by_role("button", name="Sign out", exact=True).click()

    expect_sign_in_form(signed_in_page)
    expect(signed_in_page.locator("[data-sidebar=sidebar]")).to_have_count(0)
