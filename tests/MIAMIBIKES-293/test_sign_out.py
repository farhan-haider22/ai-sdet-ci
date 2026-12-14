import allure
from playwright.sync_api import Page, expect

from admin_page import (
    expect_sign_in_page,
    menu_link,
    open_admin,
    session_expired,
    sign_out_button,
    top_bar,
    user_button,
)

# Each test signs in on its own page, so its sign-out never ends the session other tests share.


def sign_out(page: Page) -> None:
    user_button(page).click()
    sign_out_button(page).click()


@allure.id("568")
@allure.title("TC-07 Sign out returns to the sign-in page without admin menu, top bar or session-expired message")
def test_sign_out_returns_to_sign_in(page: Page, sign_in):
    sign_in(page)
    open_admin(page)
    sign_out(page)
    expect_sign_in_page(page)
    expect(menu_link(page, "Dashboard")).to_have_count(0)
    expect(menu_link(page, "Manage Companies")).to_have_count(0)
    expect(user_button(page)).to_have_count(0)
    expect(top_bar(page)).to_have_count(0)
    expect(session_expired(page)).to_have_count(0, timeout=1000)


@allure.id("569")
@allure.title("TC-08 Browser Back after sign-out does not reopen the admin area")
def test_back_after_sign_out(page: Page, sign_in):
    sign_in(page)
    open_admin(page)
    sign_out(page)
    expect_sign_in_page(page)
    page.go_back()
    page.reload()
    expect_sign_in_page(page)
    expect(menu_link(page, "Dashboard")).to_have_count(0)
