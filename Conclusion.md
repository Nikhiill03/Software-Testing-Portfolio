# Conclusion

## What was done
This portfolio covers the testing lifecycle of the EatSure website (https://www.eatsure.com), tested as a black box on the live site on 29-11-2026:
- a test plan, with a Rules Register filled from a discovery pass
- 40 test cases designed with Equivalence Partitioning, Boundary Value Analysis, a Decision Table and State Transition testing
- execution of all 40 cases with screenshot evidence
- 8 defect reports
- Selenium (Python + pytest) automation of 12 checks

No order was placed and no payment was attempted. Testing stopped at the delivery-address step.

## Results
- 40 planned, 39 executed: **36 passed, 3 failed, 0 blocked, 1 NA**. Pass rate is 92.3% of executed cases.
- Failed: TC-EP-04 (DEF-001), TC-ST-06 (DEF-002), TC-ST-09 (DEF-006). NA: TC-BVA-09, because there is no maximum quantity.
- **8 defects**: 1 Medium, 7 Low, and none Critical or High. The most important is DEF-001: the login form accepts a number starting with 1 and says an OTP was sent.
- Automation: 12 Selenium tests, 11 passed and 1 failed. The failure is TC-EP-04, which automatically reproduces DEF-001. Debugging the automation also taught a practical lesson: a fresh test browser has no saved state (here, the delivery location), so tests must set up their own preconditions.

## Key Learnings
- **The discovery pass changed the design.** Two of the planned boundaries, minimum order and free-delivery threshold, do not exist on the site (no minimum order; a delivery fee is charged even at Rs 774). Without a requirements document, the real rules had to be found first. The boundary and decision-table cases were then moved to the limits the site does enforce: the coupon minimums of Rs 349 (FIRSTTIME) and Rs 149 (SMALLBITE).
- **BVA found the exact edge of a rule.** SMALLBITE applies at exactly Rs 149 but not at Rs 141 ("add items worth Rs 8"), so the boundary is inclusive. The "add items worth Rs X" message also proved the FIRSTTIME edge at Rs 349, even when an exact Rs 348 cart could not be built.
- **EP exposed a validation gap.** The "starts with 0–5" partition is easy to miss, and it was the one that failed (DEF-001). The other partitions (letters, empty, 9 and 11 digits) were all handled correctly.
- **State transition testing covered more than the happy path.** It showed the resend timer (30 s), the wrong-OTP counter, which behaved inconsistently (DEF-002), and that logout exists only behind "Change User" on checkout (DEF-005).
- **A decision table kept the coupon/login combinations systematic.** It showed that logged-out users never see a coupon field, so the login condition dominates the other two.
- **Testing a live, location- and time-dependent site needs flexibility.** One outlet closed mid-session, so testing continued at another serviceable pincode, and the change is recorded.
- **Keeping locators in one config file** (`config.py`) kept the Selenium tests maintainable. A failing automated test (TC-EP-04) is a useful way to reproduce a defect.

## Challenges
- No source code or requirement document, so rules were observed and recorded in the Rules Register.
- OTP login cannot be automated; the OTP flow was tested manually with the tester's own phone.
- Buy-1-Get-1 offers on almost every item made it hard to build exact cart totals for coupon boundaries.
- To avoid locking the tester's real number, the repeated wrong-OTP test (TC-ST-06) was run on a dummy number that the site wrongly accepts.
- Real orders and payments were deliberately not tested.

## Future Scope
- Retest the 8 defects after fixes and update their status.
- API testing with Postman once endpoints are known.
- Performance testing of search and cart.
- Running the automated checks in a CI pipeline (GitHub Actions).
