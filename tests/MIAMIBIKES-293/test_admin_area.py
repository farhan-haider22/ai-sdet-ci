import re

import allure
from playwright.sync_api import Page, expect

from admin_page import (
    ADMIN_MENU,
    ROLE,
    menu_link,
    open_admin,
    sign_out_button,
    top_bar,
    user_button,
)


@allure.id("564")
@allure.title("TC-03 Admin area shows Super Admin in the top bar and the four admin menu items")
def test_admin_top_bar_and_menu(signed_in_page: Page):
    page = signed_in_page
    open_admin(page)
    expect(top_bar(page).get_by_text("Super Admin", exact=True)).to_be_visible()
    for name in ADMIN_MENU:
        expect(menu_link(page, name)).to_be_visible()


@allure.id("565")
@allure.title("TC-04 User menu shows the role as Site Owner or Super Admin")
def test_user_menu_shows_role(signed_in_page: Page):
    page = signed_in_page
    open_admin(page)
    user_button(page).click()
    expect(sign_out_button(page)).to_be_visible()
    expect(top_bar(page).locator("p").filter(has_text=ROLE).first).to_be_visible()
    expect(page.get_by_text("This entrance is for platform administrators")).to_have_count(0)


@allure.id("567")
@allure.title("TC-06 User menu offers Sign out")
def test_user_menu_offers_sign_out(signed_in_page: Page):
    page = signed_in_page
    open_admin(page)
    user_button(page).click()
    expect(sign_out_button(page)).to_be_visible()


@allure.id("570")
@allure.title("TC-09 Reload keeps the Site Owner signed in on /admin")
def test_reload_keeps_signed_in(signed_in_page: Page):
    page = signed_in_page
    open_admin(page)
    page.reload()
    expect(menu_link(page, "Dashboard")).to_be_visible()
    expect(top_bar(page).get_by_text("Super Admin", exact=True)).to_be_visible()
    expect(page).to_have_url(re.compile(r"/admin/?(\?.*)?$"))
