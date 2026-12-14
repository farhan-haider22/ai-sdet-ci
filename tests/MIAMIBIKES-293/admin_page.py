"""Locators of the CRM.BIKE sign-in page and admin area, as seen in the app."""
import re

import pytest
from playwright.sync_api import Page, expect

ADMIN_MENU = ["Dashboard", "Manage Companies", "User Management", "Disputes"]
ROLE = re.compile(r"^(Site Owner|Super Admin)$")


def username(page: Page):
    return page.get_by_role("textbox", name="Username")


def password(page: Page):
    return page.get_by_role("textbox", name="Password")


def sign_in_button(page: Page):
    return page.get_by_role("button", name="Sign In")


def top_bar(page: Page):
    return page.locator("header")


def user_button(page: Page):
    return page.get_by_role("button", name="Hi,")


def sign_out_button(page: Page):
    return page.get_by_role("button", name="Sign out")


def menu_link(page: Page, name: str):
    return page.get_by_role("link", name=name, exact=True)


def session_expired(page: Page):
    return page.get_by_text(re.compile("session has expired", re.I))


def skip_if_wrong_role(page: Page) -> None:
    """Ticket: a shop dashboard or the platform-admin entrance message means the wrong account."""
    if page.get_by_text("This entrance is for platform administrators").count() or not re.search(
        r"/admin", page.url
    ):
        pytest.skip("Blocked (wrong test account)")


def open_admin(page: Page) -> None:
    page.goto("/admin")
    expect(menu_link(page, "Dashboard")).to_be_visible()
    skip_if_wrong_role(page)


def expect_sign_in_page(page: Page) -> None:
    expect(username(page)).to_be_visible()
    expect(password(page)).to_be_visible()
    expect(sign_in_button(page)).to_be_visible()
