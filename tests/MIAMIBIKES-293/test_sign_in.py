import re

import allure
from helpers import SIDEBAR_LINKS
from helpers import expect_sign_in_form
from helpers import sidebar
from playwright.sync_api import Page
from playwright.sync_api import expect


@allure.id("472")
@allure.title("TC-01 Sign-in page shows Username, Password and Sign In")
def test_sign_in_page_shows_form(page: Page) -> None:
    page.goto("/admin")
    expect_sign_in_form(page)


@allure.id("473")
@allure.title("TC-02 Site Owner signs in and lands in /admin with sidebar navigation")
def test_site_owner_lands_in_admin(page: Page, sign_in) -> None:
    sign_in(page)
    expect(page).to_have_url(re.compile("/admin"))
    expect(page.locator("header").get_by_text("Super Admin").first).to_be_visible()
    for name in SIDEBAR_LINKS:
        expect(sidebar(page).get_by_role("link", name=name, exact=True)).to_have_count(1)
