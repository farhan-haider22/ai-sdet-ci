"""Sign-in steps of CRM.BIKE for the Site Owner test account."""

from playwright.sync_api import Page
from playwright.sync_api import expect

SET_VALUE = """(element, value) => {
    const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
    setter.call(element, value);
    element.dispatchEvent(new Event('input', { bubbles: true }));
}"""


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto("/admin")
    page.get_by_label("Username", exact=True).evaluate(SET_VALUE, email)
    page.get_by_label("Password", exact=True).evaluate(SET_VALUE, password)
    page.get_by_role("button", name="Sign In").click()
    page.wait_for_url("**/admin**")
    expect(page.get_by_role("button", name="Hi,")).to_be_visible()
