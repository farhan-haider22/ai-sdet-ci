"""The sign-in steps of CRM.BIKE."""

import re

from playwright.sync_api import Page
from playwright.sync_api import expect


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto("/login")
    page.get_by_role("textbox", name="Username").fill(email)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Sign In", exact=True).click()
    expect(page).to_have_url(re.compile(r"/admin/?$"), timeout=30_000)
