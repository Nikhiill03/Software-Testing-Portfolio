# Test Automation (Selenium + pytest)

Additional activity: UI automation of selected EatSure test cases on the live website.

| Automated check | Module | Technique | Expected outcome |
|-----------------|--------|-----------|------------------|
| Landing page title contains "EatSure"; "Order Now" text present | – | Smoke | Pass |
| TC-EP-08: serviceable location page lists restaurants | M1 | EP | Pass |
| TC-EP-02, TC-EP-03, TC-BVA-01: invalid mobile rejected with "Invalid mobile number" | M1 | EP / BVA | Pass |
| TC-EP-04: number starting with 1 rejected | M1 | EP | **Fail** (reproduces DEF-001) |
| TC-EP-02: letters cannot be typed in the phone field | M1 | EP | Pass |
| TC-BVA-03: 11th digit not accepted (field keeps 10) | M1 | BVA | Pass |
| TC-EP-05: search "Pizza" shows "Showing N results" | M2 | EP | Pass |
| TC-EP-06, TC-EP-07: search "xyzabc" / "@#$%" shows "No search result found" | M2 | EP | Pass |

Total: 12 automated tests. OTP login, cart, coupons and checkout are tested **manually**: OTPs need a real phone, and checkout must not go near payment. The scripts never submit the tester's real mobile number. The only number they submit that the site accepts is the dummy 1234567890 (TC-EP-04, because of DEF-001).

## Locators
The locators in `config.py` were inspected on the live site on 29-11-2026, with the same approach as `discover_locators.py` (dumping the visible inputs and buttons):

| Name | Locator |
|------|---------|
| Location page (no location prompt) | `https://www.eatsure.com/bengaluru/jakkasandra-fc` |
| Sign In (header) | `//span[normalize-space()='Sign In']` |
| Mobile field | `id=phone_number` (maxlength 10, inputmode numeric) |
| Continue button | `//button[normalize-space()='Continue']` |
| Validation message | `//span[normalize-space()='Invalid mobile number']` |
| OTP boxes | `input.otpInput` |
| Search (header) | `//span[normalize-space()='Search']` |
| Search box | `input[placeholder='What would you like to eat today?']` |
| No results | `//div[normalize-space()='No search result found']` |

If the site changes, run `python discover_locators.py`, navigate to the page, press Enter, and update `config.py`.

## Setup and run
```
cd 05_Test_Automation
pip install -r requirements.txt
pytest -v --html=../06_Test_Reports/automation_report.html --self-contained-html
```
Chrome must be installed (Selenium 4 downloads the driver automatically). Failed tests save a screenshot to `../07_Screenshots/AUTO_FAIL_*.png`.

## Results
Run on 29-11-2026 on macOS (Apple Silicon), Python 3.14.5, pytest 9.2.0, selenium 4.54.0, pytest-html 4.2.0, Google Chrome.

**Final run: `1 failed, 11 passed in 76.87s`**, 0 skipped. Terminal: `../07_Screenshots/automation_run.png`.

| Test | Result |
|------|--------|
| Landing page title / "Order Now" text | Passed (2) |
| TC-EP-08 serviceable location page | Passed |
| TC-EP-02, TC-EP-03, TC-BVA-01 invalid mobile rejected | Passed (3) |
| TC-EP-02 letters cannot be typed | Passed |
| TC-BVA-03 11th digit not accepted | Passed |
| TC-EP-05 search "Pizza" shows results | Passed |
| TC-EP-06, TC-EP-07 search shows "No search result found" | Passed (2) |
| **TC-EP-04 number starting with 1 rejected** | **Failed, as expected**: `error shown=False, OTP screen shown=True`. This reproduces defect DEF-001 automatically |

**How the scripts were debugged (two earlier runs):**
- Runs 1 and 2 ended `4 failed, 8 passed`. The 3 search tests timed out. Cause: EatSure stores the delivery location in the browser's localStorage, so a fresh Selenium browser has no location and search has no store to search in. Fix: `set_location()` now chooses pincode 560034 on the landing page first, as a new user would.
- The search checks also looked only at the *first* matching element, and typed the whole keyword at once. They now wait for *any* visible match and type one character at a time, the way a user does. After both fixes all search tests passed.
- These were script problems, not site defects, so nothing was logged for them. The manual results for TC-EP-05/06/07 had already passed.
