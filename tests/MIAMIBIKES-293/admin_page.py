"""Locators and steps shared by the MIAMIBIKES-293 tests."""

from playwright.sync_api import Locator
from playwright.sync_api import Page
from playwright.sync_api import expect

SIDEBAR_LINKS = ("Dashboard", "Manage Companies", "User Management", "Disputes")
LOGOUT_URL = "**/user/v2/logout/"


def sidebar(page: Page) -> Locator:
    return page.locator("[data-sidebar=sidebar]")


def user_menu_button(page: Page) -> Locator:
    return page.get_by_role("button", name="Hi,")


def sign_out_button(page: Page) -> Locator:
    return page.get_by_role("button", name="Sign out")


def open_user_menu(page: Page) -> None:
    user_menu_button(page).click()
    expect(sign_out_button(page)).to_have_count(1)


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_label("Username", exact=True)).to_have_count(1)
    expect(page.get_by_label("Password", exact=True)).to_have_count(1)
    expect(page.get_by_role("button", name="Sign In")).to_have_count(1)


def expect_signed_out(page: Page) -> None:
    expect_sign_in_form(page)
    expect(sidebar(page)).to_have_count(0)
    expect(user_menu_button(page)).to_have_count(0)


def sign_out(page: Page) -> None:
    open_user_menu(page)
    sign_out_button(page).click()
