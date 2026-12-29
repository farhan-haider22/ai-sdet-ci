"""Locators and small steps of the Help & Support page, shared by the AQT-30 tests."""

import re

from playwright.sync_api import Locator
from playwright.sync_api import Page
from playwright.sync_api import expect

FULL_NAME_LIMIT = 100
SUBJECT_LIMIT = 200
UPLOAD_PROMPT = "Choose a file or drag it here"
# A valid 1x1 PNG: enough for the upload field, nothing is sent until Submit Ticket is clicked.
PNG_BYTES = (
    b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x06\x00\x00\x00"
    b"\x1f\x15\xc4\x89\x00\x00\x00\rIDATx\x9cc\xf8\xff\xff?\x00\x05\xfe\x02\xfe\xa7\x9a\xa0\xa0"
    b"\x00\x00\x00\x00IEND\xaeB`\x82"
)


def sidebar_link(page: Page) -> Locator:
    return page.get_by_role("link", name="Help & Support").first


def open_support(page: Page) -> None:
    """Reach Help & Support by clicking its sidebar item, as a user does."""
    page.goto("/")
    sidebar_link(page).click()
    expect(page.get_by_text("Submit a Ticket")).to_be_visible()


def field(page: Page, name: str) -> Locator:
    """A text field of the Submit a Ticket form by its label (Full name, Email, Subject, Message)."""
    return page.get_by_role("textbox", name=re.compile(f"^{name}", re.I))


def submit_button(page: Page) -> Locator:
    return page.get_by_role("button", name="Submit Ticket")


def fill_form(page: Page, **values: str) -> None:
    """Fill the form with test data; a keyword (full_name, email, subject, message) overrides one."""
    data = {
        "full_name": "AI SDET Test",
        "email": "ai-sdet-test@example.com",
        "subject": "Test request, please ignore",
        "message": "Automated test request, please ignore.",
    } | values
    field(page, "Full name").fill(data["full_name"])
    field(page, "Email").fill(data["email"])
    field(page, "Subject").fill(data["subject"])
    field(page, "Message").fill(data["message"])


def choose_png(page: Page, name: str = "screenshot.png") -> None:
    page.locator("input[type=file]").set_input_files(
        files=[{"name": name, "mimeType": "image/png", "buffer": PNG_BYTES}]
    )
