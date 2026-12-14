"""The sign-in steps of CRM.BIKE, run by the sign_in and signed_in_page fixtures."""

from playwright.sync_api import Page
from playwright.sync_api import expect

SET_VALUE = """(input, value) => {
    const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
    setter.call(input, value);
    input.dispatchEvent(new Event('input', { bubbles: true }));
}"""


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto("/admin")
    page.get_by_label("Username", exact=True).evaluate(SET_VALUE, email)
    page.get_by_label("Password", exact=True).evaluate(SET_VALUE, password)
    page.get_by_role("button", name="Sign In").click()
    expect(page.get_by_role("button", name="Hi,")).to_be_visible(timeout=30_000)
