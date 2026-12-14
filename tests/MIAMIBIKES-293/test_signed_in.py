import allure
from helpers import user_menu_button
from playwright.sync_api import Page
from playwright.sync_api import expect


@allure.id("474")
@allure.title("TC-03 Signed-in account is the Site Owner (Super Admin)")
def test_account_is_site_owner(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    user_menu_button(signed_in_page).click()
    expect(signed_in_page.get_by_text("Site Owner").first).to_be_visible()
    expect(signed_in_page.get_by_text("This entrance is for platform administrators")).to_have_count(0)


@allure.id("475")
@allure.title("TC-04 No error is shown after sign-in and no section is stuck loading")
def test_no_error_and_no_loading(signed_in_page: Page) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.wait_for_load_state("networkidle")
    expect(signed_in_page.locator("[data-type=error]")).to_have_count(0)
    expect(signed_in_page.get_by_role("status")).to_have_count(0)


@allure.id("479")
@allure.title("TC-08 Reload keeps the user signed in; a fresh browser must sign in")
def test_reload_keeps_session_fresh_context_does_not(signed_in_page: Page, new_context) -> None:
    signed_in_page.goto("/admin")
    signed_in_page.reload()
    expect(user_menu_button(signed_in_page)).to_have_count(1)
    fresh = new_context().new_page()
    fresh.goto("/admin")
    expect(fresh.get_by_label("Username", exact=True)).to_have_count(1)
    expect(user_menu_button(fresh)).to_have_count(0)
