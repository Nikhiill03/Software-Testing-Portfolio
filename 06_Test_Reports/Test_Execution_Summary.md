# Test Execution Summary – EatSure Website

| Field | Details |
|-------|---------|
| Application | EatSure (https://www.eatsure.com) |
| Build / Version | Live production site as of 29-11-2026 |
| Test period | 29-11-2026 to 29-11-2026 |
| Environment | Google Chrome 158.0.8127.38, Windows 11; pincode 560054 (BEL Road) for location, login and search; 560034 (Koramangala / Jakkasandra FC) for cart and checkout after the BEL Road outlet went out of business hours; 194101 (Leh) as the non-serviceable location |
| Test account | New EatSure account on the tester's own mobile number (no saved address or payment method); no order placed, no payment made |
| Executed by | Paridhi Khemka (M1), Nikhil S Bhat (M2, M3), Akanksh Mahesh (M4), Barath K (M5) |

## 1. Overall Results

| Total planned | Executed | Passed | Failed | Blocked | NA | Pass % (of executed) |
|---------------|----------|--------|--------|---------|----|----------------------|
| 40 | 39 | 36 | 3 | 0 | 1 | 92.3% |

"Executed" excludes the 1 NA case. Pass % = 36 / 39.

## 2. Results by Module

| Module | Planned | Passed | Failed | Blocked | NA |
|--------|---------|--------|--------|---------|----|
| M1 Location & Login | 17 | 15 | 2 | 0 | 0 |
| M2 Search & Menu | 3 | 3 | 0 | 0 | 0 |
| M3 Cart | 4 | 3 | 0 | 0 | 1 |
| M4 Offers & Checkout | 13 | 13 | 0 | 0 | 0 |
| M5 Session & Access | 3 | 2 | 1 | 0 | 0 |
| **Total** | **40** | **36** | **3** | **0** | **1** |

## 3. Results by Technique

| Technique | Planned | Passed | Failed | Blocked | NA |
|-----------|---------|--------|--------|---------|----|
| Equivalence Partitioning | 9 | 8 | 1 | 0 | 0 |
| Boundary Value Analysis | 13 | 12 | 0 | 0 | 1 |
| Decision Table | 9 | 9 | 0 | 0 | 0 |
| State Transition | 9 | 7 | 2 | 0 | 0 |

Failed: TC-EP-04 (DEF-001), TC-ST-06 (DEF-002), TC-ST-09 (DEF-006). NA: TC-BVA-09, because no maximum quantity exists (R5 = None).

## 4. Defect Summary

| Severity | Count |
|----------|-------|
| Critical | 0 |
| High | 0 |
| Medium | 1 |
| Low | 7 |
| **Total** | **8** |

| ID | Title | Severity | Source |
|----|-------|----------|--------|
| DEF-001 | Mobile number starting with 1 is accepted and an OTP is "sent" | Medium | TC-EP-04 |
| DEF-002 | Wrong-OTP attempt counter is inconsistent | Low | TC-ST-06 |
| DEF-003 | Savings banner text ends with "undefined" | Low | Exploratory |
| DEF-004 | Coupon chip shows Rs 200 saved, bill reduces by Rs 199 | Low | Exploratory (TC-BVA-11) |
| DEF-005 | No logout option in menu/profile | Low | Exploratory (TC-ST-07) |
| DEF-006 | Account page blank when logged out | Low | TC-ST-09 |
| DEF-007 | Bill summary loading skeleton never resolves when logged out | Low | Exploratory |
| DEF-008 | Landing page offer text differs from coupon terms | Low | Exploratory |

Details: `../04_Defect_Reports/Defect_Summary_Log.md`

## 5. Rules Observed

| Rule | Observed |
|------|----------|
| R1 Login | Mobile number + OTP; new numbers fill a Sign Up form (name) first |
| R2 Mobile format | Digits only, max 10; first digit not validated (DEF-001) |
| R3 OTP length | 4 digits; 5 wrong attempts allowed |
| R4 Resend timer | 30 seconds |
| R5 Max quantity | None (20 accepted) |
| R6 Minimum order | None observed (Rs 109 cart accepted) |
| R7 Free delivery | None observed (fee charged from Rs 109 to Rs 774) |
| R8 Delivery fee | Rs 62 shown struck out; Rs 14 charged on small carts, Rs 12 on larger carts |
| R9 FIRSTTIME | 50% off up to Rs 500, first 3 orders, eligible total ≥ Rs 349, not with BOGO, Oven Story only |
| R10 Serviceable area | 560054 and 560034 serviceable; 194101 not serviceable |
| R11 Login before checkout | Required |

Because R6 and R7 do not exist, the boundary cases planned for them were moved to the coupon minimums the site does enforce: FIRSTTIME at Rs 349 and SMALLBITE at Rs 149. The decision table was moved to FIRSTTIME too (see section 6 of the test case design).

## 6. Automation Results
See `../05_Test_Automation/README.md` (Results).

Final run on 29-11-2026 (macOS, Python 3.14.5, selenium 4.54.0, Chrome): **12 automated tests: 11 passed, 1 failed, 0 skipped** (76.87 s). Evidence: `../07_Screenshots/automation_run.png`.

- The one failure is **TC-EP-04**. It is the intended result: Selenium confirmed the site accepts 1234567890 and shows the OTP screen, reproducing **DEF-001**.
- All other automated checks agree with the manual results (smoke ×2, TC-EP-08, TC-EP-02 ×2, TC-EP-03, TC-BVA-01, TC-BVA-03, TC-EP-05, TC-EP-06, TC-EP-07).
- Two earlier runs failed the 3 search tests because of a script problem: a fresh browser has no saved delivery location. This was fixed in the script and not logged as a defect (see `../05_Test_Automation/README.md`).
- Not automated by design: OTP login (needs a real phone), cart, coupons and checkout (must stay away from payment).

## 7. Observations and Risks
- Input validation on the login form is partial: length and digits are checked, but not the first digit (DEF-001), and the wrong-OTP counter is inconsistent (DEF-002).
- Coupon rules are stricter than the landing page suggests (minimum value, brand restriction, BOGO exclusion: DEF-008), and the displayed saving differs by Rs 1 from the bill (DEF-004).
- Session handling works (refresh and back keep the session; logged-out users cannot see account data), but logout is hard to find (DEF-005) and account URLs show a blank page when logged out (DEF-006).
- Testing stopped at the delivery-address step: no address was added, no payment was attempted and no order was placed, as required by the plan.
- The site is location- and time-dependent: the BEL Road outlet went "out of business hours" during testing, so checkout tests continued at 560034.
- TC-ST-06 (repeated wrong OTP) was run on the dummy number 1234567890, accepted because of DEF-001, so the tester's own number would not be locked.

## 8. Exit Criteria Check

| Criterion | Met? |
|-----------|------|
| All planned test cases executed or marked Blocked / NA with reason | Yes: 39 executed, 1 NA with reason, 0 Blocked |
| All defects found are reported | Yes: 8 defect reports in `04_Defect_Reports/` |
| Execution summary prepared | Yes (this document) |
