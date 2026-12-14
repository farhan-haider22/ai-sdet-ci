"""The steps of the CRM.BIKE sign-in form."""

from playwright.sync_api import Page

SET_VALUE = """(element, value) => {
    Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value").set.call(element, value);
    element.dispatchEvent(new Event("input", { bubbles: true }));
}"""


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto("/admin")
    page.get_by_label("Username", exact=True).evaluate(SET_VALUE, email)
    page.get_by_label("Password", exact=True).evaluate(SET_VALUE, password)
    page.get_by_role("button", name="Sign In").click()
    page.wait_for_url("**/admin**")
    page.get_by_role("button", name="Hi,").wait_for()
