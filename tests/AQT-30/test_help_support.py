"""AQT-30: the Submit a Ticket form of the Help & Support page."""

import re

import allure
import pytest
from playwright.sync_api import Page
from playwright.sync_api import expect
from support_page import FULL_NAME_LIMIT
from support_page import SUBJECT_LIMIT
from support_page import UPLOAD_PROMPT
from support_page import choose_png
from support_page import field
from support_page import fill_form
from support_page import open_support
from support_page import sidebar_link
from support_page import submit_button

MEGABYTE = 1024 * 1024


def _expect_nothing_sent(page: Page, kept: str = "Subject") -> None:
    """The form is still there with what was typed in the `kept` field: nothing was submitted."""
    expect(page.get_by_text("Submit a Ticket")).to_be_visible()
    expect(field(page, kept)).not_to_have_value("")


def _expect_form_cleared(page: Page) -> None:
    for name in ("Email", "Subject", "Message"):
        expect(field(page, name)).to_have_value("")


@allure.id("35")
@allure.title("TC-01 Form shows its fields and markers")
def test_form_shows_its_fields_and_markers(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    for name in ("Full name", "Email", "Subject", "Message"):
        expect(signed_in_page.get_by_role("textbox", name=re.compile(rf"^{name}\*$", re.I))).to_be_visible()
    expect(signed_in_page.get_by_text(re.compile(r"screenshot \(optional\)", re.I))).to_be_visible()
    expect(signed_in_page.get_by_text(UPLOAD_PROMPT)).to_be_visible()
    expect(submit_button(signed_in_page)).to_be_visible()


@allure.id("37")
@allure.title("TC-02 Full name is pre-filled")
def test_full_name_is_prefilled(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    greeting = signed_in_page.get_by_text(re.compile(r"^Hi, ")).inner_text()
    user_name = greeting.removeprefix("Hi, ").strip()
    expect(field(signed_in_page, "Full name")).to_have_value(user_name)


@allure.id("38")
@allure.title("TC-03 Direct URL returns to sign-in")
def test_direct_url_returns_to_sign_in(signed_in_page: Page) -> None:
    signed_in_page.goto("/")
    address = sidebar_link(signed_in_page).get_attribute("href")
    signed_in_page.goto(address)
    expect(signed_in_page).to_have_url(re.compile(r"/login"))
    expect(signed_in_page.get_by_text(re.compile("session has expired", re.I))).to_be_visible()


@allure.id("36")
@allure.title("TC-04 Empty Subject is refused")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_empty_subject_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page, subject="")
    submit_button(signed_in_page).click()
    _expect_nothing_sent(signed_in_page, kept="Message")


@allure.id("34")
@allure.title("TC-05 Empty Message is refused")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_empty_message_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page, message="")
    submit_button(signed_in_page).click()
    _expect_nothing_sent(signed_in_page)
    expect(signed_in_page.get_by_text("Message is required")).to_be_visible()


@allure.id("39")
@allure.title("TC-06 Empty Email is refused")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_empty_email_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page, email="")
    submit_button(signed_in_page).click()
    _expect_nothing_sent(signed_in_page)


@allure.id("40")
@allure.title("TC-07 Empty Full name is refused")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_empty_full_name_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page, full_name="")
    submit_button(signed_in_page).click()
    _expect_nothing_sent(signed_in_page)


@allure.id("41")
@allure.title("TC-08 Invalid email is refused")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_invalid_email_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page, email="abc")
    submit_button(signed_in_page).click()
    _expect_nothing_sent(signed_in_page)
    expect(signed_in_page.get_by_text("Enter a valid email address")).to_be_visible()


@allure.id("42")
@allure.title("TC-09 Full name accepts 100 characters")
def test_full_name_accepts_100_characters(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    name = field(signed_in_page, "Full name")
    name.fill("W" * FULL_NAME_LIMIT)
    name.press("Tab")
    expect(name).to_have_value("W" * FULL_NAME_LIMIT)
    expect(signed_in_page.get_by_text(re.compile("at most", re.I))).to_have_count(0)


@allure.id("43")
@allure.title("TC-10 Full name refuses 101 characters")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_full_name_refuses_101_characters(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    name = field(signed_in_page, "Full name")
    name.fill("W" * (FULL_NAME_LIMIT + 1))
    name.press("Tab")
    expect(signed_in_page.get_by_text("Full name can be at most 100 characters")).to_be_visible()


@allure.id("44")
@allure.title("TC-11 Subject limit is 200 characters")
@pytest.mark.skip(reason="PARKED: Question: exact validation message")
def test_subject_limit_is_200_characters(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    subject = field(signed_in_page, "Subject")
    subject.fill("S" * SUBJECT_LIMIT)
    subject.press("Tab")
    expect(signed_in_page.get_by_text(re.compile("at most", re.I))).to_have_count(0)
    subject.fill("S" * (SUBJECT_LIMIT + 1))
    subject.press("Tab")
    expect(signed_in_page.get_by_text("Subject can be at most 200 characters")).to_be_visible()


@allure.id("45")
@allure.title("TC-12 Longest Full name keeps the card intact")
def test_longest_full_name_keeps_the_card_intact(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    card = signed_in_page.locator("form").first
    width_before = card.bounding_box()["width"]
    field(signed_in_page, "Full name").fill("W" * FULL_NAME_LIMIT)
    expect(field(signed_in_page, "Full name")).to_have_value("W" * FULL_NAME_LIMIT)
    assert card.bounding_box()["width"] == width_before, "the card changed width"
    scroll_width, window_width = signed_in_page.evaluate(
        "[document.documentElement.scrollWidth, window.innerWidth]"
    )
    assert scroll_width <= window_width, "the page scrolls sideways"


@allure.id("46")
@allure.title("TC-13 Valid submit confirms and clears")
@pytest.mark.skip(reason="PARKED: Question: confirmation text and site")
def test_valid_submit_confirms_and_clears(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page)
    submit_button(signed_in_page).click()
    _expect_form_cleared(signed_in_page)


@allure.id("47")
@allure.title("TC-14 Double click on Submit sends one request")
@pytest.mark.skip(reason="PARKED: Question: confirmation text and site")
def test_double_click_on_submit_sends_one_request(signed_in_page: Page) -> None:
    posts = []
    signed_in_page.on("request", lambda request: posts.append(request) if request.method == "POST" else None)
    open_support(signed_in_page)
    fill_form(signed_in_page)
    submit_button(signed_in_page).dblclick()
    _expect_form_cleared(signed_in_page)
    assert len(posts) == 1, f"{len(posts)} requests were sent"


@allure.id("48")
@allure.title("TC-15 Request without a file is sent")
@pytest.mark.skip(reason="PARKED: Question: confirmation text and site")
def test_request_without_a_file_is_sent(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    fill_form(signed_in_page)
    submit_button(signed_in_page).click()
    _expect_form_cleared(signed_in_page)


@allure.id("49")
@allure.title("TC-16 Attached file name shows and can be removed")
def test_attached_file_name_shows_and_can_be_removed(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    choose_png(signed_in_page)
    expect(signed_in_page.get_by_text("screenshot.png")).to_be_visible()
    signed_in_page.get_by_role("button", name=re.compile("remove|delete|clear", re.I)).click()
    expect(signed_in_page.get_by_text("screenshot.png")).to_have_count(0)
    expect(signed_in_page.get_by_text(UPLOAD_PROMPT)).to_be_visible()


@allure.id("50")
@allure.title("TC-17 Wrong file type is refused")
@pytest.mark.skip(reason="PARKED: Question: allowed file types and message")
def test_wrong_file_type_is_refused(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    signed_in_page.locator("input[type=file]").set_input_files(
        files=[{"name": "document.pdf", "mimeType": "application/pdf", "buffer": b"%PDF-1.4\n%%EOF\n"}]
    )
    expect(signed_in_page.get_by_text("document.pdf")).to_have_count(0)
    expect(signed_in_page.get_by_text(UPLOAD_PROMPT)).to_be_visible()


@allure.id("51")
@allure.title("TC-18 10 MB file boundary")
@pytest.mark.skip(reason="PARKED: Question: size limit and message")
def test_10_mb_file_boundary(signed_in_page: Page) -> None:
    open_support(signed_in_page)
    upload = signed_in_page.locator("input[type=file]")
    upload.set_input_files(
        files=[{"name": "too-big.png", "mimeType": "image/png", "buffer": bytes(10 * MEGABYTE + 1)}]
    )
    expect(signed_in_page.get_by_text("too-big.png")).to_have_count(0)
    upload.set_input_files(
        files=[{"name": "at-limit.png", "mimeType": "image/png", "buffer": bytes(10 * MEGABYTE)}]
    )
    expect(signed_in_page.get_by_text("at-limit.png")).to_be_visible()
