# Defect Summary Log

All defects below were observed on the live site on 29-11-2026 (Chrome 158, Windows 11). Status is "New" because they cannot be assigned or fixed from outside EatSure. Each defect has its own report with steps and screenshots.

| Defect ID | Title | Module | Linked TC | Severity | Priority | Status |
|-----------|-------|--------|-----------|----------|----------|--------|
| [DEF-001](DEF-001.md) | Mobile number starting with 1 is accepted and an OTP is 'sent' | M1 | TC-EP-04 | Medium | P2 | New |
| [DEF-002](DEF-002.md) | Wrong-OTP attempt counter is inconsistent (goes up instead of down) | M1 | TC-ST-06 | Low | P3 | New |
| [DEF-003](DEF-003.md) | Savings banner text ends with the word 'undefined' | M4 | Found during TC-DT-01 / TC-DT-03 (exploratory) | Low | P3 | New |
| [DEF-004](DEF-004.md) | Coupon shows 'Rs 200 Saved' but the item and bill reduce the price by Rs 199 | M4 | Found during TC-BVA-11 / TC-DT-01 | Low | P3 | New |
| [DEF-005](DEF-005.md) | No logout option in the menu or profile; logout only via 'Change User' on checkout | M5 | TC-ST-07 | Low | P3 | New |
| [DEF-006](DEF-006.md) | Opening an account page while logged out shows a blank page | M5 | TC-ST-09 | Low | P3 | New |
| [DEF-007](DEF-007.md) | Bill summary shows a loading skeleton forever when logged out | M4 | Found during TC-EP-02 to TC-BVA-08 (exploratory, logged-out checkout) | Low | P3 | New |
| [DEF-008](DEF-008.md) | Landing page advertises 'FLAT 50% OFF' but coupon terms are 'upto Rs 500, above Rs 349' | M4 | Found during R9 discovery (exploratory) | Low | P3 | New |

**Totals:** 8 defects: Critical 0, High 0, Medium 1, Low 7.
- 3 came from failed planned test cases: DEF-001 (TC-EP-04), DEF-002 (TC-ST-06), DEF-006 (TC-ST-09).
- 5 were found outside the planned checks while executing: DEF-003, DEF-004, DEF-005, DEF-007, DEF-008.

### Observations that were checked and NOT logged as defects
- **Cart emptied right after login** ("1 item removed from cart – went out of stock"): at the same moment the BEL Road outlet showed "Store out of business hours", so this was a real availability change, not a login bug (`OBS-item-removed-store-offline.png`, `OBS-store-out-of-business-hours.png`).
- **FIRSTTIME asked for "Rs 200 more" on a Rs 349 mixed cart**: the coupon counts only Oven Story items; the site confirmed "Coupon is not applicable on brand" for The 99 Pizza (`OBS-firsttime-counts-ovenstory-items-only.png`, `OBS-coupon-not-applicable-on-brand.png`). This is a business rule, though the terms do not mention it (see DEF-008).
- **Order Total slightly lower than the sum of listed beverage prices** (e.g. 4 cans at Rs 67 counted as Rs 266): consistent with tax-inclusive MRP pricing on packaged drinks, so it was not logged.
