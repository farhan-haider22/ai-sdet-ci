import re

import allure
from admin_page import LOGOUT_URL
from admin_page import expect_signed_out
from admin_page import open_user_menu
from admin_page import sidebar
from admin_page import sign_out
from admin_page import sign_out_button
from playwright.sync_api import Page
from playwright.sync_api import expect


@allure.id("467")
@allure.title("TC-05 User menu offers Sign out and signing out leaves the admin area")
def test_user_menu_offers_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    open_user_menu(signed_in_page)
    expect(sign_out_button(signed_in_page)).to_have_count(1)
    sign_out_button(signed_in_page).click()
    expect(sidebar(signed_in_page)).to_have_count(0)


@allure.id("468")
@allure.title("TC-06 After sign-out the sign-in page with Username and Password is shown again")
def test_sign_in_page_after_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    sign_out(signed_in_page)
    expect_signed_out(signed_in_page)
    expect(signed_in_page.get_by_text("Your session has expired")).to_have_count(0)


@allure.id("469")
@allure.title("TC-07 After sign-out the admin area cannot be reached by browser Back or direct URL")
def test_admin_unreachable_after_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    sidebar(signed_in_page).get_by_role("link", name="Disputes").click()
    sign_out(signed_in_page)
    expect(signed_in_page).to_have_url(re.compile(r"expired=1"))
    expect_signed_out(signed_in_page)
    signed_in_page.go_back()
    expect_signed_out(signed_in_page)
    signed_in_page.goto("/admin")
    expect_signed_out(signed_in_page)


@allure.id("471")
@allure.title("TC-09 Sign-out ends the session on the server")
def test_sign_out_request_is_authorised(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    open_user_menu(signed_in_page)
    with signed_in_page.expect_response(LOGOUT_URL) as response_info:
        sign_out_button(signed_in_page).click()
    response = response_info.value
    assert "authorization" in response.request.all_headers()
    assert response.status != 401  # noqa: PLR2004
