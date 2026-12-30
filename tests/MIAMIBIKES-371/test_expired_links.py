"""MIAMIBIKES-371: altered receipt and pay links. Read-only: only opens pages, sends nothing."""

import allure
from playwright.sync_api import Page
from playwright.sync_api import Response
from playwright.sync_api import expect

# The app's backend serves the receipt and pay links, not the address of the app itself.
BACKEND = "https://django.onlinecrmpro.com"
# Made up, so it opens nobody's receipt. The marker can be searched for in the logs.
FAKE_TOKEN = "QA371FAKE:1abcde:notarealsignature"

RECEIPT_TEXT = "Please contact the shop for a new copy of your receipt."
PAY_TEXT = "Please contact the shop for a new payment link."


def open_link(page: Page, path: str) -> Response:
    response = page.goto(f"{BACKEND}{path}")
    assert response is not None, f"No answer for {path}"
    return response


def expect_expired(page: Page, response: Response) -> None:
    expect(page.get_by_role("heading", name="This link has expired", exact=True)).to_be_visible()
    assert response.status == 400


@allure.id("68")
@allure.title("TC-01 An altered receipt link shows the link expired page")
def test_altered_receipt_link(page: Page) -> None:
    response = open_link(page, f"/crm/receipts/{FAKE_TOKEN}/")

    expect_expired(page, response)
    expect(page).to_have_title("Link expired")
    expect(page.get_by_text(RECEIPT_TEXT, exact=True)).to_be_visible()


@allure.id("69")
@allure.title("TC-02 An altered receipt PDF link shows the link expired page and no PDF")
def test_altered_receipt_pdf_link(page: Page) -> None:
    response = open_link(page, f"/crm/receipts/{FAKE_TOKEN}/pdf/")

    expect_expired(page, response)
    expect(page.get_by_text(RECEIPT_TEXT, exact=True)).to_be_visible()
    assert response.headers["content-type"].startswith("text/html")


@allure.id("67")
@allure.title("TC-03 An altered pay link shows the link expired page and offers no payment")
def test_altered_pay_link(page: Page) -> None:
    response = open_link(page, f"/crm/pay/{FAKE_TOKEN}/")

    expect_expired(page, response)
    expect(page.get_by_text(PAY_TEXT, exact=True)).to_be_visible()
    expect(page.get_by_role("button")).to_have_count(0)


@allure.id("70")
@allure.title("TC-04 Altered links under /stripe/ show the same link expired page")
def test_altered_links_under_stripe(page: Page) -> None:
    for path in (
        f"/stripe/receipts/{FAKE_TOKEN}/",
        f"/stripe/receipts/{FAKE_TOKEN}/pdf/",
        f"/stripe/pay/{FAKE_TOKEN}/",
    ):
        expect_expired(page, open_link(page, path))


@allure.id("71")
@allure.title("TC-05 The link expired page does not show the private part of the link")
def test_expired_page_hides_private_part(page: Page) -> None:
    for path in (
        f"/crm/receipts/{FAKE_TOKEN}/",
        f"/crm/receipts/{FAKE_TOKEN}/pdf/",
        f"/crm/pay/{FAKE_TOKEN}/",
    ):
        response = open_link(page, path)
        expect_expired(page, response)
        assert "QA371FAKE" not in response.text(), f"The page for {path} shows the private part"
