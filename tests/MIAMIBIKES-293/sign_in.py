"""Sign-in steps of CRM.BIKE, used by the signed_in_page and sign_in fixtures."""

import os
import re

from playwright.sync_api import Page
from playwright.sync_api import expect


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto(os.environ["BASE_URL"])
    page.get_by_role("textbox", name="Username").fill(email)
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Sign In").click()
    expect(page).to_have_url(re.compile(r"/admin"))
