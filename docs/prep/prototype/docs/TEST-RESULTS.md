# Test results — synthetic prototype (recorded run)

> PREP ONLY, Muse-assisted, invented Northbeam data. This records a
> local prototype test run on 30 December 2026. It is not Mohammed Ibrahim Memon's Claude
> run and not graded evidence.

- Command: `python3 -m unittest discover -s tests -v` (from `docs/prep/prototype/`)
- Environment: Python 3.12.3, standard library only, no installs
- Result: **16 tests, OK** (exit 0)

```text
test_duplicate_never_auto_applied (test_receivables.CanonicalNorthbeam.test_duplicate_never_auto_applied) ... ok
test_with_human_confirmation (test_receivables.CanonicalNorthbeam.test_with_human_confirmation) ... ok
test_without_confirmation (test_receivables.CanonicalNorthbeam.test_without_confirmation) ... ok
test_amount_mismatch_not_applied (test_receivables.MatchingRules.test_amount_mismatch_not_applied) ... ok
test_confirmation_unknown_payment_raises (test_receivables.MatchingRules.test_confirmation_unknown_payment_raises) ... ok
test_confirmed_overpayment_rejected (test_receivables.MatchingRules.test_confirmed_overpayment_rejected) ... ok
test_confirmed_part_payment (test_receivables.MatchingRules.test_confirmed_part_payment) ... ok
test_customer_mismatch (test_receivables.MatchingRules.test_customer_mismatch) ... ok
test_every_payment_decided_once_and_reconciles (test_receivables.MatchingRules.test_every_payment_decided_once_and_reconciles) ... ok
test_exact_match_settles (test_receivables.MatchingRules.test_exact_match_settles) ... ok
test_no_reference_needs_person_even_if_amount_fits (test_receivables.MatchingRules.test_no_reference_needs_person_even_if_amount_fits) ... ok
test_overpayment_not_applied (test_receivables.MatchingRules.test_overpayment_not_applied) ... ok
test_second_exact_payment_is_duplicate (test_receivables.MatchingRules.test_second_exact_payment_is_duplicate) ... ok
test_unknown_reference (test_receivables.MatchingRules.test_unknown_reference) ... ok
test_aging_buckets (test_receivables.ValidationAndAging.test_aging_buckets) ... ok
test_money_rejects_zero_negative_and_3dp (test_receivables.ValidationAndAging.test_money_rejects_zero_negative_and_3dp) ... ok

----------------------------------------------------------------------
Ran 16 tests in 0.002s

OK
```

## Sample-run headline numbers (same session)

| Run | Payments | Matched | Needs a person | Open |
| --- | ---: | ---: | ---: | ---: |
| No confirmation | 3100.00 | 2000.00 | 1100.00 | 1050.00 |
| With human confirmation | 3100.00 | 2300.00 | 800.00 | 750.00 |

Full generated reports: `../sample-output/`. Diagram validated as
well-formed XML (`assets/matching-flow.svg`).
