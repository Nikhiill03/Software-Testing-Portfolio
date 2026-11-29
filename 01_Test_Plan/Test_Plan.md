# Test Plan – EatSure Food Ordering Website

| Field | Details |
|-------|---------|
| Project | EatSure – https://www.eatsure.com |
| Document | Test Plan v1.2 (Rules Register filled after discovery pass) |
| Prepared by | Akanksh Mahesh, Barath K, Nikhil S Bhat, Paridhi Khemka |
| Date | 29 November 2026 |

## 1. Introduction
This plan describes how the EatSure website will be tested as a black box: scope, approach, environment, risks and exit criteria. No source code or requirement document is available, so business rules are recorded in the Rules Register (section 6) as they are observed.

## 2. Objectives
- Verify that the core customer flows (choose location, log in, search, add to cart, apply offer, reach checkout) behave sensibly.
- Find defects in input validation, business rules and session handling.
- Provide evidence of testing via test cases, execution logs, defect reports and automation.

## 3. Application Overview
EatSure is an online food ordering platform. The public landing page offers a "Locate Me" location option, an "Order Now" button, ordering from multiple restaurants in one order, a first-order coupon (FIRSTTIME, advertised as flat 50% off) and free home delivery above a minimum order value. The discovery pass on 29 Nov 2026 observed the real rules (section 6). Login is by mobile number + 4-digit OTP, and every brand runs Buy-1-Get-1 offers. Coupons are brand-specific, and no free-delivery threshold was found.

## 4. Scope

### In scope (modules)
| ID | Module | Functionalities |
|----|--------|-----------------|
| M1 | Location & Login | Location selection, mobile number + OTP login, resend OTP |
| M2 | Search & Menu | Search by dish/brand, menu view |
| M3 | Cart | Add/remove item, quantity limits |
| M4 | Offers & Checkout | Coupons (FIRSTTIME, SMALLBITE, invalid code), bill summary and delivery fee, checkout up to the delivery-address step |
| M5 | Session & Access | Logout, session persistence, access to protected pages |

### Out of scope
- Completing any real payment or placing a real order
- Load / performance and security penetration testing
- Mobile apps (website only)
- Third-party payment gateway internals

## 5. Test Approach

| Level / Type | Technique | Tool |
|--------------|-----------|------|
| Functional (black-box) | Equivalence Partitioning, Boundary Value Analysis | Manual |
| Business rules | Decision Table Testing | Manual |
| Login / session flow | State Transition Testing | Manual |
| UI automation (additional activity) | Selenium WebDriver + pytest | Python |

## 6. Rules Register
Test cases refer to these rules by name. The observed values were recorded during the discovery pass (see `03_Test_Execution/Run_Sheet.md`, Phase 1) before execution, each with a screenshot as evidence.

| Ref | Rule | Initial information | Observed value (29 Nov 2026) | Evidence |
|-----|------|---------------------|------------------------------|----------|
| R1 | Login method | Assumed mobile number + OTP | Mobile number + OTP. A new number first gets a Sign Up form (Name required, Email optional), then the OTP screen. Login is also reachable from the header "Sign In" and from checkout | `R01-signup-new-number.png`, `TC-EP-01.png` |
| R2 | Mobile number format | Assumed 10 digits, first digit 6–9 | Field `phone_number`: numbers only (letters cannot be typed), maxlength 10, error "Invalid mobile number" for empty / short input. **First digit is not validated**: 1234567890 is accepted (DEF-001) | `TC-EP-02.png`, `TC-BVA-01.png`, `TC-BVA-03.png`, `TC-EP-04.png` |
| R3 | OTP length `L` | Unknown | 4 digits (4 separate boxes); "Enter OTP" disabled until 4 digits entered; up to 5 wrong attempts ("n/5 attempts left") | `TC-BVA-04.png`, `TC-ST-03.png` |
| R4 | OTP resend timer | Unknown | 30 seconds ("Retry in 00:30"), then a "Resend SMS" link | `R04-resend-after-30s.png`, `TC-ST-05.png` |
| R5 | Max quantity per item `MAX_QTY` | Unknown | None: quantity 20 accepted with no message | `R05-qty-20-no-limit.png` |
| R6 | Minimum order value `MIN_ORDER` | Unknown | None observed: Rs 109 and Rs 149 single-item carts showed a normal bill and checkout steps, with no minimum-order message | `R08-bill-at-149.png` |
| R7 | Free delivery threshold `FREE_DEL` | Metadata said Rs 99 / Rs 249 (conflicting) | None observed: a delivery fee was charged at every value tried, from Rs 109 to Rs 774 | `R07-bill-at-375.png` |
| R8 | Delivery fee `DEL_FEE` | Unknown | Shown as Rs 62 struck out ("Delivery Savings"); charged Rs 14 on Rs 109–149 carts and Rs 12 on Rs 176–774 carts (560034, before an address is chosen). Platform fee Rs 18 struck → Rs 5.9 and packaging charges are added under "Taxes & Charges" | `R08-bill-at-149.png`, `R07-bill-at-375.png` |
| R9 | Coupon FIRSTTIME | Landing page: flat 50% off first order | Terms in coupon list: "50% off upto 500 on your 1st 3 orders above Rs. 349. Not applicable on buy1get1"; applies to Oven Story items only ("Coupon is not applicable on brand" for The 99 Pizza). Other coupons: SMALLBITE Rs 40 off on Rs 149+, PARTY 25% off on Rs 599+. Landing text differs from terms (DEF-008) | `R09-coupon-terms.png`, `R09-offer-banner.png`, `OBS-coupon-not-applicable-on-brand.png` |
| R10 | Serviceable area | Depends on location | Serviceable: 560054 (BEL Road) and 560034 (Koramangala / Jakkasandra FC). Not serviceable: 194101 (Leh) → "Service isn't available at this location yet". The BEL Road outlet showed "Store out of business hours" at about 19:45, so cart and checkout tests used 560034 | `TC-EP-08.png`, `TC-EP-09.png`, `OBS-store-out-of-business-hours.png` |
| R11 | Login required before checkout | Unknown | Yes: logged-out checkout shows "To place your order now, log in to your account"; address, payment and coupon sections are not available until login | `R11-checkout-login-required.png` |

> Where a rule does not exist (for example there is no minimum order), the value is recorded as "None" and the dependent test case is marked NA with a note.

## 7. Test Environment

| Item | Details |
|------|---------|
| Application URL | https://www.eatsure.com |
| Browser | Google Chrome 158.0.8127.38 |
| OS | Windows 11 |
| Account | Tester's own mobile number (OTP login); no saved payment details, no saved address |
| Tools | Selenium, pytest, Git/GitHub |

## 8. Entry Criteria
- Website reachable; location with serviceable area available.
- Rules Register filled for the rules each test case depends on.

## 9. Exit Criteria
- All planned test cases executed or marked Blocked / N/A with a reason.
- All defects found are reported.
- Test execution summary prepared.

## 10. Defect Management
- Defects logged in `04_Defect_Reports/` using the template there.
- Severity: Critical, High, Medium, Low. Priority: P1, P2, P3.
- Lifecycle: New, Assigned, Fixed, Retested, Closed / Reopened.

## 11. Roles and Responsibilities

| Member | USN | Responsibility |
|--------|-----|----------------|
| Akanksh Mahesh | 1MS23IS006 | M4 Offers & Checkout: test design and execution |
| Barath K | 1MS23IS026 | M5 Session & Access: test design and execution |
| Nikhil S Bhat | 1MS23IS077 | M2 Search & Menu, M3 Cart: test design and execution; test plan, Selenium automation |
| Paridhi Khemka | 1MS23IS085 | M1 Location & Login: test design and execution; defect reports, execution summary and conclusion |

## 12. Risks and Mitigation

| Risk | Mitigation |
|------|------------|
| Rules not documented | Record observed values in the Rules Register with screenshots |
| OTP SMS delays or limits on the tester's number | Space out login attempts; mark test Blocked with reason if rate-limited |
| Site layout changes | Keep Selenium locators in one config file |
| Live commercial site | No real payment or order; no request flooding or repeated failed logins beyond the planned cases |
| Location-dependent behaviour | Record the pincode used for every test |

## 13. Deliverables
Test plan, test case design, execution log, defect reports, Selenium scripts, execution summary, screenshots, conclusion.
