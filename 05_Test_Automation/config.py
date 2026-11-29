"""Central configuration for EatSure Selenium tests.

Locators below were inspected on the live site on 29 Nov 2026 (Chrome 158, Windows 11)
with the help of discover_locators.py / browser DevTools. If the site layout changes,
re-run `python discover_locators.py` and update the values here. A value set to None
makes the dependent tests skip instead of fail.
"""
from selenium.webdriver.common.by import By

BASE_URL = "https://www.eatsure.com"

# Delivery location. EatSure keeps the chosen location in the browser's localStorage
# ("currentLocation"); a fresh Selenium browser has none, so tests that need menus or
# search first choose this pincode on the landing page, like a new user would.
TEST_PINCODE = "560034"                      # Koramangala / Jakkasandra FC (serviceable)
LOCATION_URL = "https://www.eatsure.com/bengaluru/jakkasandra-fc"
LANDING_LOCATION_INPUT = (By.XPATH, "//input[contains(translate(@placeholder,'DELIVRY','delivry'),'delivery')]")
LOCATION_SUGGESTION = (By.XPATH, "(//*[not(self::input)][normalize-space(text())='560034'])[1]")
CONFIRM_LOCATION_BUTTON = (By.XPATH, "//*[self::button or @role='button' or self::div][normalize-space()='Confirm Location And Proceed']")

# Text confirmed on the public landing page
HOME_ORDER_BUTTON_TEXT = "Order Now"
HOME_LOCATE_BUTTON_TEXT = "Locate Me"
LOCATION_PAGE_HEADING_TEXT = "Choose From Trusted Restaurants"

# --- Login (M1) ---
# Header "Sign In" opens a modal with the phone number field.
SIGN_IN_LINK = (By.XPATH, "//span[normalize-space()='Sign In']")
MOBILE_INPUT = (By.ID, "phone_number")              # type=text, inputmode=numeric, maxlength=10
LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[normalize-space()='Continue']")
VALIDATION_MESSAGE = (By.XPATH, "//span[normalize-space()='Invalid mobile number']")
OTP_INPUTS = (By.CSS_SELECTOR, "input.otpInput")      # 4 boxes appear once an OTP is sent

# --- Search (M2) ---
SEARCH_OPEN = (By.XPATH, "//span[normalize-space()='Search']")
SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder='What would you like to eat today?']")
RESULT_COUNT_TEXT = (By.XPATH, "//*[contains(text(), 'Showing')]")          # "Showing 335 results"
NO_RESULTS_MESSAGE = (By.XPATH, "//*[contains(text(), 'No search result found')]")
