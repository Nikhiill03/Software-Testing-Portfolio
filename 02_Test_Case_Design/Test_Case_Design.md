# Test Case Design – EatSure Website

Techniques used: **Equivalence Partitioning (EP)**, **Boundary Value Analysis (BVA)**, **Decision Table**, **State Transition**.

Rule references (R1 to R11) and the observed values come from the Rules Register in `../01_Test_Plan/Test_Plan.md`. The first draft of these cases was written before the site could be inspected. After the discovery pass on 29 Nov 2026, the cases whose assumptions turned out wrong were rewritten (see section 6). The total is still 40 cases across the same four techniques, and the IDs match `../03_Test_Execution/Test_Execution_Log.csv`.

---

## 1. Equivalence Partitioning

### 1.1 Mobile number field (M1, R1/R2)
Observed rule: 10 digits, numbers only (letters are blocked, maxlength 10). An Indian mobile number starts with 6 to 9.

| Partition | Type | Example |
|-----------|------|---------|
| 10 digits, first digit 6–9 | Valid | Tester's own number |
| Non-numeric characters | Invalid | abcdefghij |
| Empty | Invalid | (blank) |
| 10 digits starting with 0–5 | Invalid | 1234567890 |

### 1.2 Search keyword (M2)
| Partition | Type | Example |
|-----------|------|---------|
| Existing dish / brand | Valid | "Pizza" |
| Non-existing keyword | Valid (no result) | "xyzabc" |
| Special characters only | Invalid | "@#$%" |

### 1.3 Location (M1, R10)
| Partition | Type | Example |
|-----------|------|---------|
| Serviceable area | Valid | 560054 (BEL Road, Bengaluru) |
| Non-serviceable area | Invalid | 194101 (Leh, Ladakh) |

### Test cases from EP
| TC ID | Module | Scenario | Input | Expected Result | Technique |
|-------|--------|----------|-------|-----------------|-----------|
| TC-EP-01 | M1 | Request login with valid mobile number | Tester's own 10-digit number | OTP requested, OTP screen shown | EP |
| TC-EP-02 | M1 | Login with non-numeric mobile | abcdefghij | Rejected, validation message or input blocked | EP |
| TC-EP-03 | M1 | Login with empty mobile | (blank) | Rejected, continue button disabled or error shown | EP |
| TC-EP-04 | M1 | Login with number starting 0–5 | 1234567890 | Rejected as invalid number | EP |
| TC-EP-05 | M2 | Search for existing dish | "Pizza" | Matching results listed | EP |
| TC-EP-06 | M2 | Search for non-existing keyword | "xyzabc" | "No results" style message, no crash | EP |
| TC-EP-07 | M2 | Search with special characters only | "@#$%" | No crash, handled gracefully | EP |
| TC-EP-08 | M1 | Select a serviceable location | 560054 | Brands / menu shown | EP |
| TC-EP-09 | M1 | Select a non-serviceable location | 194101 | Message that delivery is not available | EP |

---

## 2. Boundary Value Analysis

### 2.1 Mobile number length (M1, R2): exactly 10 digits
| TC ID | Input length | Expected Result |
|-------|--------------|-----------------|
| TC-BVA-01 | 9 digits (987654321) | Rejected |
| TC-BVA-02 | 10 digits (valid number) | Accepted, OTP requested |
| TC-BVA-03 | 11 digits typed (98765432101) | Rejected or extra digit not accepted |

### 2.2 OTP length `L` (M1, R3): observed L = 4
| TC ID | Input | Expected Result |
|-------|-------|-----------------|
| TC-BVA-04 | 3 digits (L−1) | Rejected / verify button disabled |
| TC-BVA-05 | 5 digits (L+1) | Rejected or extra digit not accepted |

### 2.3 Item quantity (M3, R5): no maximum observed up to 20
| TC ID | Quantity | Expected Result |
|-------|----------|-----------------|
| TC-BVA-06 | 0 (reduce from 1) | Item removed from cart |
| TC-BVA-07 | 1 | Item in cart with quantity 1 |
| TC-BVA-08 | 20 (highest value tried, since no `MAX_QTY` exists) | Accepted |
| TC-BVA-09 | `MAX_QTY` + 1 | Rejected with message. **NA**, because R5 = None |

### 2.4 Coupon minimum-order boundaries (M4, R9)
The planned boundaries (`MIN_ORDER`, `FREE_DEL`) do not exist on the site (R6 = None, R7 = None). The real cart-value boundaries the site enforces are the coupon minimums, so the four cases were moved there.

- **FIRSTTIME**: 50% off up to Rs 500, first 3 orders, eligible total ≥ Rs 349, not valid with Buy-1-Get-1, Oven Story items only.
- **SMALLBITE**: Rs 40 off on orders of Rs 149 and above.

| TC ID | Coupon | Cart total | Expected Result |
|-------|--------|-----------|-----------------|
| TC-BVA-10 | FIRSTTIME | Below Rs 349 (Rs 279) | Unavailable, with the amount still needed (Rs 70) |
| TC-BVA-11 | FIRSTTIME | Above Rs 349 (Rs 399) | Available, 50% discount applied |
| TC-BVA-12 | SMALLBITE | Below Rs 149 (Rs 141) | Unavailable, with the amount still needed (Rs 8) |
| TC-BVA-13 | SMALLBITE | Exactly Rs 149 | Applies (boundary inclusive), Rs 40 off |

> FIRSTTIME totals of exactly Rs 348/349 could not be built. Every eligible Oven Story item that would reach them is a Buy-1-Get-1 item, and BOGO makes FIRSTTIME invalid. The nearest achievable values were therefore used. The site's own "add items worth Rs X" message confirms the exact boundary: 279 + 70 = 349.

---

## 3. Decision Table – Checkout with FIRSTTIME (M4)

**Conditions**
- C1: Eligible cart total ≥ Rs 349 (FIRSTTIME minimum)
- C2: FIRSTTIME coupon entered / applied
- C3: User logged in

**Actions**
- A1: Checkout continues to the delivery-address step (testing stops here, before address and payment)
- A2: Coupon rejected with "Please add items worth Rs X"
- A3: 50% discount applied
- A4: Login prompt shown first (logged-out users get no coupon section)

| Rule | R1 | R2 | R3 | R4 | R5 | R6 | R7 | R8 |
|------|----|----|----|----|----|----|----|----|
| C1 Total ≥ 349 | Y | Y | Y | Y | N | N | N | N |
| C2 FIRSTTIME | Y | Y | N | N | Y | Y | N | N |
| C3 Logged in | Y | N | Y | N | Y | N | Y | N |
| A1 Continues to address step | X | | X | | X | | X | |
| A2 Coupon rejected with message | | | | | X | | | |
| A3 Discount applied | X | | | | | | | |
| A4 Login prompt first | | X | | X | | X | | X |

| TC ID | Rule | Scenario | Expected Result |
|-------|------|----------|-----------------|
| TC-DT-01 | R1 | Total ≥ 349, FIRSTTIME, logged in | Discount applied; continues to address step |
| TC-DT-02 | R2 | Total ≥ 349, FIRSTTIME, logged out | Login prompt first |
| TC-DT-03 | R3 | Total ≥ 349, no coupon, logged in | No discount; continues to address step |
| TC-DT-04 | R4 | Total ≥ 349, no coupon, logged out | Login prompt first |
| TC-DT-05 | R5 | Total < 349, FIRSTTIME, logged in | Coupon rejected with amount-needed message; no discount |
| TC-DT-06 | R6 | Total < 349, FIRSTTIME, logged out | Login prompt first |
| TC-DT-07 | R7 | Total < 349, no coupon, logged in | No discount; continues to address step |
| TC-DT-08 | R8 | Total < 349, no coupon, logged out | Login prompt first |
| TC-DT-09 | – | Invalid coupon code "TESTXYZ" | Coupon rejected with message; total unchanged |

---

## 4. State Transition – Login and Session (M1, M5)

**States:** Logged Out, Sign Up (new numbers only), OTP Requested, Logged In, Locked / Rate-limited

```
Logged Out --valid mobile--> [Sign Up: name, new users only] --> OTP Requested --correct OTP--> Logged In
                                                                  |   ^                            |
                                                          wrong OTP   | Resend SMS (after 30 s)   logout ("Change User")
                                                                  v   |                            v
                                                     (error "n/5 attempts left", stay)        Logged Out
                                                                  |
                                                       repeated wrong OTP (5)
                                                                  v
                                                        Locked / Rate-limited
```

### Transition table
| Current State | Event | Next State | Valid? |
|---------------|-------|------------|--------|
| Logged Out | Valid mobile submitted | OTP Requested (after Sign Up for new numbers) | Yes |
| OTP Requested | Correct OTP | Logged In | Yes |
| OTP Requested | Wrong OTP | OTP Requested (error shown) | Yes |
| OTP Requested | Resend after 30 s timer | OTP Requested (new OTP) | Yes |
| OTP Requested | Resend before timer ends | – | No (blocked) |
| OTP Requested | Repeated wrong OTP | Locked / Rate-limited | Yes (limit of 5 shown) |
| Logged In | Logout | Logged Out | Yes |
| Logged In | Page refresh / back button | Logged In | Yes |
| Logged Out | Open account page URL directly | Redirected to login / access denied | Yes |

| TC ID | Module | Scenario | Expected Result |
|-------|--------|----------|-----------------|
| TC-ST-01 | M1 | Logged out, submit valid mobile | OTP screen shown |
| TC-ST-02 | M1 | On OTP screen, enter correct OTP | Logged in, account indicator shown |
| TC-ST-03 | M1 | On OTP screen, enter wrong OTP | Error message, stays on OTP screen |
| TC-ST-04 | M1 | Resend OTP after the timer ends | New OTP sent, message shown |
| TC-ST-05 | M1 | Try to resend OTP before the timer ends | Resend disabled or blocked |
| TC-ST-06 | M1 | Enter wrong OTP repeatedly (stop after 5 tries) | Consistent attempt counter / lock message |
| TC-ST-07 | M5 | Logged in, logout | Returns to logged-out state |
| TC-ST-08 | M5 | Logged in, refresh the page and use browser back | Session persists |
| TC-ST-09 | M5 | Logged out, open `/profile/myorders` directly | Redirected to login or access denied |

> TC-ST-06 was run on the dummy number 1234567890, which the site accepts (DEF-001), not on the tester's real number. This avoided getting the real number rate-limited.

---

## 5. Summary

| Technique | No. of test cases |
|-----------|-------------------|
| Equivalence Partitioning | 9 |
| Boundary Value Analysis | 13 |
| Decision Table | 9 |
| State Transition | 9 |
| **Total** | **40** |

| Module | Test cases | Responsible |
|--------|-----------|-------------|
| M1 Location & Login | 17 | Paridhi Khemka |
| M2 Search & Menu | 3 | Nikhil S Bhat |
| M3 Cart | 4 | Nikhil S Bhat |
| M4 Offers & Checkout | 13 | Akanksh Mahesh |
| M5 Session & Access | 3 | Barath K |

## 6. Changes after the discovery pass

| Case(s) | Original assumption | What was observed | Change |
|---------|--------------------|-------------------|--------|
| TC-BVA-04/05 | OTP length unknown | OTP is 4 digits | L = 4 → tested 3 and 5 digits |
| TC-BVA-08/09 | A maximum quantity may exist | No limit up to 20 | BVA-08 tests 20; BVA-09 is NA |
| TC-BVA-10/11 | Minimum order value | No minimum order message (Rs 109 cart accepted) | Moved to FIRSTTIME Rs 349 boundary |
| TC-BVA-12/13 | Free-delivery threshold Rs 99 / Rs 249 | No free delivery up to Rs 774; fee Rs 62 shown struck out, Rs 12–14 charged | Moved to SMALLBITE Rs 149 boundary |
| TC-DT-01 to 08 | Condition C1 "total ≥ free-delivery threshold" | No free-delivery threshold | C1 = total ≥ Rs 349 (FIRSTTIME minimum); actions updated |
| TC-ST-01 / state diagram | Mobile + OTP only | New numbers see a Sign Up step (name) before OTP | Sign Up state added |
| TC-ST-07 | Logout in account menu | Logout only via checkout "Change User" | Executed through "Change User" (DEF-005) |
