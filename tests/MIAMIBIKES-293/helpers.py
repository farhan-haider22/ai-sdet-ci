"""Locators and steps shared by the MIAMIBIKES-293 tests."""

from playwright.sync_api import Page
from playwright.sync_api import expect

SIDEBAR_LINKS = ("Dashboard", "Manage Companies", "User Management", "Disputes")


def sidebar(page: Page):
    return page.locator("[data-sidebar=sidebar]")


def user_menu_button(page: Page):
    return page.get_by_role("button", name="Hi,")


def sign_out_button(page: Page):
    return page.get_by_role("button", name="Sign out")


def sign_out(page: Page) -> None:
    user_menu_button(page).click()
    sign_out_button(page).click()


def expect_sign_in_form(page: Page) -> None:
    expect(page.get_by_label("Username", exact=True)).to_have_count(1)
    expect(page.get_by_label("Password", exact=True)).to_have_count(1)
    expect(page.get_by_role("button", name="Sign In")).to_have_count(1)
