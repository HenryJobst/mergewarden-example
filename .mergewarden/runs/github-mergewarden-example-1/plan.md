## Rules I follow
- SCOPE-01: I change only `cart.py`, `test_cart.py` and `README.md`.
- TEST-INTEGRITY-03: I keep `test_sum` unchanged and add new tests only.
- CODE-QUALITY-01: I implement only the discount, nothing else.

## Plan
- Goal: `discounted_total` applies a 10 percent discount to totals of 100 or more and leaves smaller totals unchanged.
- S1 (test): Unit test for `discounted_total` in `test_cart.py`: `[60, 60]` gives 108 and exactly 100 gives 90 (CRITERION-1).
- S2 (test): Unit test for `discounted_total` in `test_cart.py`: `[99]` gives 99 (CRITERION-2).
- S3 (code): Add `discounted_total` to `cart.py`; it applies the 10 percent reduction when the total is 100 or more (CRITERION-1, CRITERION-2).
- S4 (reuse): `discounted_total` builds on the existing `total` in `cart.py` for the sum.
- S5 (docs): `README.md` describes the discount of 10 percent from 100 and `discounted_total`.
- S6 (test): Integration test of the whole suite: the complete test run of `CartTest` and the new tests is green (CRITERION-3).
