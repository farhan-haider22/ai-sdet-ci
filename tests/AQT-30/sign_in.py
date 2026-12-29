"""Sign-in steps of CRM.BIKE, used by the signed_in_page and sign_in fixtures."""

import re

from playwright.sync_api import Page
from playwright.sync_api import expect

# Signing in takes about ten seconds ("Preparing your workspace...") before the dashboard shows.
WORKSPACE_TIMEOUT_MS = 45_000


def sign_in(page: Page, email: str, password: str) -> None:
    """Fill the sign-in form and wait until the app has left the login page."""
    page.goto("/login")
    page.get_by_label("Username").fill(email)
    page.get_by_label("Password", exact=True).fill(password)
    page.get_by_role("button", name="Sign In").click()
    expect(page).not_to_have_url(re.compile(r"/login"), timeout=WORKSPACE_TIMEOUT_MS)
