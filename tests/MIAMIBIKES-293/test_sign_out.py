import re

import allure
from helpers import expect_sign_in_form
from helpers import sidebar
from helpers import sign_out
from helpers import sign_out_button
from helpers import user_menu_button
from playwright.sync_api import Page
from playwright.sync_api import expect


@allure.id("476")
@allure.title("TC-05 User menu offers Sign out and signing out leaves the admin area")
def test_user_menu_offers_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    user_menu_button(signed_in_page).click()
    expect(sign_out_button(signed_in_page)).to_have_count(1)
    sign_out_button(signed_in_page).click()
    expect(sidebar(signed_in_page)).to_have_count(0)


@allure.id("477")
@allure.title("TC-06 After sign-out the sign-in page with Username and Password is shown again")
def test_sign_in_page_after_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    sign_out(signed_in_page)
    expect_sign_in_form(signed_in_page)
    expect(sidebar(signed_in_page)).to_have_count(0)
    expect(user_menu_button(signed_in_page)).to_have_count(0)
    expect(signed_in_page.get_by_text("Your session has expired")).to_have_count(0)


@allure.id("478")
@allure.title("TC-07 After sign-out the admin area cannot be reached by browser Back or direct URL")
def test_admin_unreachable_after_sign_out(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    sidebar(signed_in_page).get_by_role("link", name="Disputes", exact=True).click()
    sign_out(signed_in_page)
    expect(signed_in_page).to_have_url(re.compile("expired=1"))
    signed_in_page.go_back()
    expect_sign_in_form(signed_in_page)
    expect(sidebar(signed_in_page)).to_have_count(0)
    signed_in_page.goto("/admin")
    expect_sign_in_form(signed_in_page)
    expect(sidebar(signed_in_page)).to_have_count(0)


@allure.id("480")
@allure.title("TC-09 Sign-out ends the session on the server")
def test_sign_out_request_is_authorised(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    user_menu_button(signed_in_page).click()
    with signed_in_page.expect_response("**/user/v2/logout/") as logout:
        sign_out_button(signed_in_page).click()
    response = logout.value
    assert "authorization" in response.request.all_headers()
    assert response.ok
