# Run Sheet – Executing the EatSure Tests

Follow the phases in order. Record only what you actually observe. Never write an expected result as the actual result.

## Ground rules
- Test on https://www.eatsure.com in Google Chrome.
- Use your own mobile number for OTP login. Do not use anyone else's number.
- **Never complete a payment or place a real order.** Stop at the payment step.
- Do not flood the site: space out OTP requests and stop wrong-OTP attempts at 5.
- Take a screenshot for every test case and save it in `../07_Screenshots/` named `TC-XX-NN.png`.
- Note the pincode / location used for every test.

## Phase 0 – Prepare (10 min)
1. Open the site, allow or enter a location in a serviceable area. Note the pincode.
2. Open Chrome DevTools (F12) to watch for console errors on pages you test.
3. Have your phone ready to receive OTPs.

## Phase 1 – Discovery pass (30 min)
Goal: find the real rules so the test values are correct. Record each finding in the **Observed value** and **Evidence** columns of the Rules Register in `../01_Test_Plan/Test_Plan.md`.

1. Start login: note whether it is mobile + OTP, email, or something else (R1). Check the mobile field's accepted length and characters (R2).
2. After OTP is sent, note the OTP length (R3) and the resend timer (R4).
3. Open a brand and add one item. Increase the quantity until a limit message appears or you reach about 20 (R5).
4. Look at cart and checkout screens for minimum order (R6), free delivery threshold (R7), delivery fee (R8) and the FIRSTTIME coupon terms (R9). Try adding items until the delivery fee changes.
5. Pick one serviceable and one non-serviceable pincode (R10).
6. Check whether checkout needs login (R11).

Commit: "Fill Rules Register from discovery pass".

## Phase 2 – Execute test cases
For each row of `Test_Execution_Log.csv`, in this order, fill Actual Result, Status (Pass / Fail / Blocked / NA), Defect ID, Screenshot, Tested By and Date.

| Order | Test cases | Notes |
|-------|-----------|-------|
| 1 | TC-EP-08, TC-EP-09 | Location first |
| 2 | TC-EP-05 to TC-EP-07 | Search |
| 3 | TC-BVA-06 to TC-BVA-09 | Cart quantity |
| 4 | TC-BVA-10 to TC-BVA-13 | Cart totals (build carts by adding items) |
| 5 | TC-EP-02 to TC-EP-04, TC-BVA-01, TC-BVA-03 | Invalid mobile inputs (no OTP sent) |
| 6 | TC-EP-01, TC-BVA-02, TC-ST-01 to TC-ST-03, TC-BVA-04, TC-BVA-05, TC-ST-04, TC-ST-05 | Real OTP flow. Do these together to limit OTP requests |
| 7 | TC-DT-01, 03, 05, 07, TC-DT-09 | Logged-in checkout combinations (stop before payment) |
| 8 | TC-ST-07 to TC-ST-09, TC-DT-02, 04, 06, 08 | Logout, then logged-out behaviour |
| 9 | TC-ST-06 | Last: wrong OTP up to 5 times; may rate-limit your number |

> Executed on 29-11-2026. All rows of `Test_Execution_Log.csv` are filled.

Mark a test **NA** when the rule does not exist (for example no maximum quantity), with a one-line reason. Mark **Blocked** if you could not run it, with a reason (for example OTP never arrived).

Commit after each group, e.g. "Execute search tests and record results".

## Phase 3 – Defects
For every Fail, create `../04_Defect_Reports/DEF-00N.md` from the template, link the screenshot, and add a row to `Defect_Summary_Log.md`. If you find a bug outside the planned cases, log it too with the steps you took. Do not log things you did not observe.

Commit: "Log defects DEF-001 to DEF-00N".

## Phase 4 – Automation
See `../05_Test_Automation/README.md`. Run `discover_locators.py` first to fill in locators, then run pytest. Commit the report and a screenshot of the run.

## Phase 5 – Reports
1. Count results from the CSV and fill `../06_Test_Reports/Test_Execution_Summary.md`.
2. Write `../Conclusion.md` from the real results and your own learnings.
3. Update the results table in `../README.md`.
4. Commit and push.

## Test data
| Item | Value |
|------|-------|
| Tester mobile number | Tester's own number (not stored in the repo; masked in screenshots) |
| Serviceable pincode | 560054 (BEL Road) for location/login/search; 560034 (Koramangala / Jakkasandra FC) for cart and checkout |
| Non-serviceable pincode | 194101 (Leh, Ladakh) |
| Valid coupon | FIRSTTIME (works only on a first-time account; check terms) |
| Invalid coupon | TESTXYZ |
| Brand/dish used for cart tests | Oven Story: Margherita Pizza (Rs 149), Plain Herbed Garlic Bread (Rs 109 + dips), combos (Rs 279 / Rs 399); The 99 Pizza: Thums Up Can (Rs 67) |
| Dummy invalid number | 1234567890 (used for TC-EP-04, TC-BVA-05, TC-ST-06) |
