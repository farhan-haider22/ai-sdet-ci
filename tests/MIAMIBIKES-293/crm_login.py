"""Shared steps for MIAMIBIKES-293: sign in as the Site Owner and open the user menu."""

import os
import re

import pytest
from playwright.sync_api import Locator, Page, expect

APP_URL = "https://app.crm.bike/"
ADMIN_URL = re.compile(r"/admin(\?.*)?$")
ADMIN_MENU = ["Dashboard", "Manage Companies", "User Management", "Disputes"]
WRONG_ROLE_TEXT = "This entrance is for platform administrators"


def set_secret(field: Locator, value: str) -> None:
    """Set an input's value without typing it, so it never reaches the report."""
    field.evaluate(
        """(el, v) => {
            const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
            setter.call(el, v);
            el.dispatchEvent(new Event('input', { bubbles: true }));
        }""",
        value,
    )


def open_sign_in(page: Page) -> None:
    page.goto(APP_URL)
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()


def submit_login(page: Page) -> None:
    set_secret(page.get_by_role("textbox", name="Username"), os.environ["TEST_USER_EMAIL"])
    set_secret(page.get_by_role("textbox", name="Password"), os.environ["TEST_USER_PASSWORD"])
    page.get_by_role("button", name="Sign In").click()


def check_admin_account(page: Page) -> None:
    """The ticket's role check: a shop account blocks the run instead of failing it."""
    if page.get_by_text(WRONG_ROLE_TEXT).is_visible():
        pytest.skip("Blocked (wrong test account): platform-administrator entrance refused")
    try:
        expect(page).to_have_url(ADMIN_URL, timeout=30_000)
    except AssertionError:
        if page.get_by_text(WRONG_ROLE_TEXT).is_visible():
            pytest.skip("Blocked (wrong test account): platform-administrator entrance refused")
        raise


def sign_in(page: Page) -> None:
    open_sign_in(page)
    submit_login(page)
    check_admin_account(page)
    expect(page.get_by_role("link", name="Manage Companies")).to_be_visible(timeout=30_000)


def user_button(page: Page) -> Locator:
    return page.get_by_role("button", name=re.compile(r"Hi, "))


def open_user_menu(page: Page) -> Locator:
    """Click "Hi, <first name>" and return the menu that opens (a plain div, no menu role)."""
    user_button(page).click()
    sign_out = page.get_by_role("button", name="Sign out")
    expect(sign_out).to_be_visible()
    return (
        page.locator("div")
        .filter(has=sign_out)
        .filter(has=page.get_by_role("link", name="Profile"))
        .last
    )


def top_bar(page: Page) -> Locator:
    return page.locator("header")


def expect_sign_in_page(page: Page) -> None:
    expect(page.get_by_role("textbox", name="Username")).to_be_visible(timeout=15_000)
    expect(page.get_by_role("textbox", name="Password")).to_be_visible()
    expect(page.get_by_role("button", name="Sign In")).to_be_visible()
