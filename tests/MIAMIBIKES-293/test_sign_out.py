import re

import allure
from playwright.sync_api import Page, expect


def sign_out(page: Page) -> None:
    page.locator("header").get_by_role("button", name=re.compile(r"Hi,")).click()
    page.get_by_role("button", name="Sign out", exact=True).click()


@allure.id("567")
@allure.title("TC-06 Sign out returns to the sign-in page")
def test_sign_out_returns_to_sign_in_page(page: Page, sign_in):
    sign_in(page)
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_visible()
    sign_out(page)
    expect(page.get_by_role("textbox", name="Username")).to_be_visible()
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_have_count(0)


@allure.id("568")
@allure.title("TC-07 Browser Back after sign-out does not reopen the admin area")
def test_back_after_sign_out_does_not_reopen_admin(page: Page, sign_in):
    sign_in(page)
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_be_visible()
    sign_out(page)
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()
    page.go_back()
    page.reload()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()
    expect(page.get_by_role("link", name="Dashboard", exact=True)).to_have_count(0)
