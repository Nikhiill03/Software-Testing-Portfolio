# Software Testing Portfolio – EatSure Food Ordering Website

## Student / Team Details

| Name | USN | Responsibility |
|------|-----|----------------|
| Akanksh Mahesh | 1MS23IS006 | M4 Offers & Checkout |
| Barath K | 1MS23IS026 | M5 Session & Access |
| Nikhil S Bhat | 1MS23IS077 | M2 Search & Menu, M3 Cart, test plan, automation |
| Paridhi Khemka | 1MS23IS085 | M1 Location & Login, defect reports, final report |

- **Institution:** M S Ramaiah Institute of Technology, Bengaluru
- **Department:** Information Science and Engineering
- **Subject:** Software Testing
- **Academic Year:** 2026–27

## Objectives

1. Understand the functionality of a real-world food ordering website (https://www.eatsure.com).
2. Apply black-box techniques: Equivalence Partitioning, Boundary Value Analysis, Decision Tables, State Transition Testing.
3. Plan, execute and document tests, and report defects in a standard format.
4. Automate selected test cases using Selenium (Python + pytest).
5. Maintain a GitHub portfolio with meaningful commits.

## Application Under Test: EatSure

EatSure is a food ordering and delivery platform where customers choose a location, browse food brands and dishes, add items to a cart, apply offers and place orders. The application is tested **as a black box on the live website**; no source code is available. Testing stops at the delivery-address step (before any payment), and no real order is placed.

### Modules Tested

| ID | Module | Key Functionality |
|----|--------|-------------------|
| M1 | Location & Login | Location selection, mobile number + OTP login (with sign-up for new numbers), resend OTP |
| M2 | Search & Menu | Search, menu browsing |
| M3 | Cart | Add/remove items, quantity changes |
| M4 | Offers & Checkout | Coupons (FIRSTTIME, SMALLBITE, invalid code), bill summary, checkout up to the delivery-address step |
| M5 | Session & Access | Logout, session persistence, access to protected pages |

> The business rules actually observed on the live site (OTP length, resend timer, coupon minimums, delivery fee, and so on) are recorded with screenshot evidence in the Rules Register in `01_Test_Plan/Test_Plan.md`.

## Project Description

This portfolio documents the test lifecycle for the EatSure website: planning, test design, execution, defect reporting, automation and final reporting.

## Repository Structure

```
Software-Testing-Portfolio
├── README.md
├── 01_Test_Plan
├── 02_Test_Case_Design
├── 03_Test_Execution
├── 04_Defect_Reports
├── 05_Test_Automation
├── 06_Test_Reports
├── 07_Screenshots
└── Conclusion.md
```

## Testing Activities Performed

| # | Activity | Location |
|---|----------|----------|
| 1 | Test plan | `01_Test_Plan/` |
| 2 | Test case design (EP, BVA, decision table, state transition) | `02_Test_Case_Design/` |
| 3 | Test execution with actual results | `03_Test_Execution/` |
| 4 | Defect identification and documentation | `04_Defect_Reports/` |
| 5 | Test execution summary | `06_Test_Reports/` |
| 6 | Additional activity: Selenium automation | `05_Test_Automation/` |

## Summary of Results

All 40 test cases were executed on the live site on 29-11-2026 (Chrome 158, Windows 11). Details are in `06_Test_Reports/Test_Execution_Summary.md`.

| Total | Passed | Failed | Blocked | N/A | Defects Found |
|-------|--------|--------|---------|-----|---------------|
| 40 | 36 | 3 | 0 | 1 | 8 (1 Medium, 7 Low) |

- **Failed:** TC-EP-04 (number starting with 1 accepted, DEF-001), TC-ST-06 (inconsistent wrong-OTP counter, DEF-002), TC-ST-09 (blank account page when logged out, DEF-006)
- **N/A:** TC-BVA-09, because the site has no maximum item quantity
- **Automation:** 12 Selenium tests, 11 passed and 1 failed. The failure is TC-EP-04, which automatically reproduces DEF-001 (`05_Test_Automation/README.md`)
