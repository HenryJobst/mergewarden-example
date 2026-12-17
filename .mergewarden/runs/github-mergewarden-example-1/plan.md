## Rules I follow
- SCOPE-01: I change only `cart.py`, `test_cart.py` and `README.md`.
- TEST-INTEGRITY-01: I keep every existing test, including `test_sum`, unchanged.
- TEST-QUALITY-04: The tests cover the boundary at 100 and a value just below it.
- CODE-QUALITY-01: I add only the discount, nothing else.

## Plan
- Goal: `discounted_total` returns the cart total reduced by 10 percent from 100 on and unchanged below 100.
- S1 (test): Unit test for `discounted_total` in `test_cart.py`: `[60, 60]` gives 108 and `[100]` gives 90 (CRITERION-1).
- S2 (test): Unit test for `discounted_total` in `test_cart.py`: `[99]` gives 99 and `[40, 59]` gives 99 (CRITERION-2).
- S3 (code): Add `discounted_total` to `cart.py`; it multiplies the total by 0.9 when the total is 100 or more (CRITERION-1, CRITERION-2).
- S4 (reuse): `discounted_total` calls the existing `total` in `cart.py` for the sum.
- S5 (docs): `README.md` states the discount rule and the name `discounted_total`.
- S6 (test): Integration test: the full test suite of the repository runs green with `test_sum` included, checked with `total` (CRITERION-3).
