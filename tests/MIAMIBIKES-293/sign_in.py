"""Sign-in steps of CRM.BIKE, used by the signed_in_page and sign_in fixtures."""

from playwright.sync_api import Page


def fill_field(page: Page, label: str, value: str) -> None:
    """Set an input through the value setter and a bubbling input event, as the app expects."""
    page.get_by_label(label, exact=True).evaluate(
        """(element, value) => {
            const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
            setter.call(element, value);
            element.dispatchEvent(new Event('input', { bubbles: true }));
        }""",
        value,
    )


def sign_in(page: Page, email: str, password: str) -> None:
    page.goto("/admin")
    fill_field(page, "Username", email)
    fill_field(page, "Password", password)
    page.get_by_role("button", name="Sign In").click()
    page.wait_for_url("**/admin**")
    page.get_by_role("button", name="Hi,").wait_for()
