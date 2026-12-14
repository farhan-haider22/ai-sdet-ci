import re

from playwright.sync_api import Page, expect


def sign_in(page: Page, email: str, password: str) -> None:
    """The CRM.BIKE sign-in form: Username, Password, Sign In."""
    page.goto("/")
    page.get_by_role("textbox", name="Username").fill(email)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Sign In").click()
    expect(page).not_to_have_url(re.compile(r"/login"), timeout=20000)
