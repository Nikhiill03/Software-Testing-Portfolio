"""Selenium tests for the EatSure website.

Safe by design: these tests never submit the tester's real mobile number and never go
near payment. Only invalid inputs are submitted on the login form.

NOTE on TC-EP-04: the dummy number 1234567890 IS accepted by EatSure (defect DEF-001), so
this test submits it and the site sends an OTP request to that (non-existent) number.
The test is expected to FAIL until the defect is fixed; it is kept to reproduce DEF-001.

Run:  pytest -v --html=../06_Test_Reports/automation_report.html --self-contained-html
"""
import time

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config as c


def wait_for(driver, locator, timeout=10):
    return WebDriverWait(driver, timeout).until(EC.visibility_of_element_located(locator))


def click(driver, locator, timeout=10):
    WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(locator)).click()


def require(*values):
    if any(v is None for v in values):
        pytest.skip("Locators not configured in config.py (run discover_locators.py)")


def open_login_form(driver):
    driver.get(c.LOCATION_URL)
    click(driver, c.SIGN_IN_LINK)
    return wait_for(driver, c.MOBILE_INPUT)


def submit_mobile(driver, value):
    field = open_login_form(driver)
    field.clear()
    if value:
        field.send_keys(value)
    click(driver, c.LOGIN_SUBMIT_BUTTON)
    time.sleep(2)  # give the page time to show either the error or the OTP screen
    return field


def set_location(driver):
    """Choose the test pincode on the landing page, as a first-time user would."""
    driver.get(c.BASE_URL)
    box = wait_for(driver, c.LANDING_LOCATION_INPUT)
    box.click()
    box.send_keys(c.TEST_PINCODE)
    try:
        click(driver, c.LOCATION_SUGGESTION, timeout=8)
    except Exception:
        box.send_keys(Keys.ARROW_DOWN, Keys.ENTER)   # fallback: pick first suggestion
    try:  # some locations ask to confirm the pin on a map
        click(driver, c.CONFIRM_LOCATION_BUTTON, timeout=4)
    except Exception:
        pass
    WebDriverWait(driver, 15).until(lambda d: "/bengaluru/" in d.current_url)


def open_search(driver):
    set_location(driver)
    time.sleep(2)  # let the location page finish loading
    click(driver, c.SEARCH_OPEN)
    return wait_for(driver, c.SEARCH_INPUT)


def type_slowly(element, text):
    """Type one character at a time, like a user, so the site's search reacts."""
    element.click()
    for ch in text:
        element.send_keys(ch)
        time.sleep(0.2)


def wait_for_visible_text(driver, locator, timeout=15):
    """Wait until ANY element matching the locator is visible (not just the first match).
    On timeout, fail with the visible page text so the HTML report shows what happened."""
    try:
        return WebDriverWait(driver, timeout).until(
            lambda d: next((e for e in d.find_elements(*locator) if e.is_displayed()), False)
        )
    except Exception:
        body = driver.find_element(By.TAG_NAME, "body").text.replace("\n", " | ")
        pytest.fail(f"Expected text not visible. URL={driver.current_url} | Visible page text: {body[:600]}")


# ---------- Smoke checks ----------
def test_home_page_loads_with_expected_title(driver):
    driver.get(c.BASE_URL)
    assert "eatsure" in driver.title.lower()


def test_home_page_shows_order_now(driver):
    driver.get(c.BASE_URL)
    xpath = f"//*[contains(normalize-space(.), '{c.HOME_ORDER_BUTTON_TEXT}')]"
    assert driver.find_elements(By.XPATH, xpath), "Order Now text not found on landing page"


def test_TC_EP_08_serviceable_location_page_lists_restaurants(driver):
    set_location(driver)
    xpath = f"//*[contains(normalize-space(.), '{c.LOCATION_PAGE_HEADING_TEXT}')]"
    assert WebDriverWait(driver, 10).until(lambda d: d.find_elements(By.XPATH, xpath))


# ---------- M1: Mobile number validation (EP / BVA), invalid inputs only ----------
@pytest.mark.parametrize("tc_id,value", [
    ("TC-EP-02", "abcdefghij"),     # non-numeric
    ("TC-EP-03", ""),               # empty
    ("TC-BVA-01", "987654321"),     # 9 digits
    ("TC-EP-04", "1234567890"),     # starts with 1 -> expected to fail (DEF-001)
])
def test_invalid_mobile_is_rejected(driver, tc_id, value):
    require(c.SIGN_IN_LINK, c.MOBILE_INPUT, c.LOGIN_SUBMIT_BUTTON, c.VALIDATION_MESSAGE)
    submit_mobile(driver, value)
    error_shown = bool(driver.find_elements(*c.VALIDATION_MESSAGE))
    otp_screen = bool(driver.find_elements(*c.OTP_INPUTS))
    assert error_shown and not otp_screen, (
        f"{tc_id}: input '{value}' was not rejected "
        f"(error shown={error_shown}, OTP screen shown={otp_screen})"
    )


def test_TC_EP_02_letters_cannot_be_typed(driver):
    require(c.SIGN_IN_LINK, c.MOBILE_INPUT)
    field = open_login_form(driver)
    field.send_keys("abcdefghij")
    assert (field.get_attribute("value") or "") == ""


def test_TC_BVA_03_eleven_digits_not_accepted_in_field(driver):
    require(c.SIGN_IN_LINK, c.MOBILE_INPUT)
    field = open_login_form(driver)
    field.send_keys("98765432101")          # typed only, never submitted
    typed = (field.get_attribute("value") or "").replace(" ", "")
    assert len(typed) == 10, f"Field holds {len(typed)} digits: {typed}"


# ---------- M2: Search (EP) ----------
def test_TC_EP_05_search_existing_dish_shows_results(driver):
    require(c.SEARCH_OPEN, c.SEARCH_INPUT, c.RESULT_COUNT_TEXT)
    box = open_search(driver)
    type_slowly(box, "Pizza")
    assert "results" in wait_for_visible_text(driver, c.RESULT_COUNT_TEXT).text.lower()


@pytest.mark.parametrize("tc_id,keyword", [
    ("TC-EP-06", "xyzabc"),
    ("TC-EP-07", "@#$%"),
])
def test_search_without_match_shows_no_results_message(driver, tc_id, keyword):
    require(c.SEARCH_OPEN, c.SEARCH_INPUT, c.NO_RESULTS_MESSAGE)
    box = open_search(driver)
    type_slowly(box, keyword)
    assert wait_for_visible_text(driver, c.NO_RESULTS_MESSAGE).is_displayed(), f"{tc_id}: no message"
