# Test Execution Instructions

The step-by-step procedure is in `Run_Sheet.md`. Summary:

1. Fill the Rules Register (Phase 1 of the run sheet) before executing.
2. Open `Test_Execution_Log.csv` in Excel / Google Sheets and run each test case on the live site.
3. Type what actually happened in **Actual Result**; set **Status** to Pass, Fail, Blocked or NA. Do not mark Pass unless actual matches expected.
4. For every Fail, create a defect in `../04_Defect_Reports/` and put its ID in **Defect ID**.
5. Save a screenshot per test case in `../07_Screenshots/` named `TC-XX-NN.png` and note the file name in **Screenshot**.
6. Fill Tested By and Date, then commit the updated CSV.

Safety: do not complete payment or place a real order.
