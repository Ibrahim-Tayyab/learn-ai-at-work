# Run log — B1 AI at Work prep prototype verification

> **PREP / SYNTHETIC VERIFICATION ONLY — NOT Mohammed Ibrahim Memon's graded run evidence.**
> Re-run by Muse on 2026-12-31 (Asia/Karachi, early morning PKT) against fork main at `a2b9c78` to confirm the
> preparation prototype in `docs/prep/` actually executes. All data is invented/
> synthetic. This log claims no bootcamp step done, no score, no defence and
> no submission readiness. Graded evidence for this bootcamp remains 0% until
> Mohammed Ibrahim Memon does the real steps himself.

Result summary: 16 unit tests; synthetic Northbeam receivables matching reconciles (payments 3100 = matched 2000 + needs-a-person 1100 without confirmation; 2300/800 with human-confirmed part-payment). Duplicates, reference-less and mismatched payments are held for a person, never auto-applied.

## Command

```text
cd docs/prep/prototype
python3 -m unittest discover -s tests -v
```

Exit status: 0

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

## Command

```text
cd docs/prep/prototype
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --as-of 2026-02-01
```

Exit status: 0

```text
# Receivables matching report — SYNTHETIC (Northbeam Pantry Co., invented)

> PREP ONLY. Muse-assisted prototype on invented data. Not Mohammed Ibrahim Memon's
> Claude run, not graded evidence, not Copperleaf, not real data.
> Nothing here is sent to a customer; a person reviews and signs.

As of: 2026-02-01

## Control check

- Payments total: 3100.00
- Matched: 2000.00
- Needs a person: 1100.00
- Reconciles (matched + needs-person = payments): True
- Open balance after matching: 1050.00

## Decisions

| Payment | Verdict | Invoice | Amount | Reason |
| --- | --- | --- | ---: | --- |
| PAY-9900 | matched | INV-4900 | 1200.00 | exact reference, amount and customer |
| PAY-9901 | needs_person | — | 300.00 | no reference given — a person must identify it |
| PAY-9902 | matched | INV-4901 | 800.00 | exact reference, amount and customer |
| PAY-9903 | needs_person | INV-4901 | 800.00 | invoice already settled — possible duplicate, person decides refund vs credit |

## Open invoices

| Invoice | Customer | Balance | Due | Days overdue | Bucket |
| --- | --- | ---: | --- | ---: | --- |
| INV-4902 | C099 | 450.00 | 2026-01-22 | 10 | 1-30 days overdue |
| INV-4903 | C099 | 600.00 | 2026-02-10 | -9 | not yet due |

## What a person still decides

- PAY-9901 (300.00): no reference given — a person must identify it.
- PAY-9903 (800.00): invoice already settled — possible duplicate, person decides refund vs credit.
```

## Command

```text
cd docs/prep/prototype
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --confirmations data/confirmations.csv --as-of 2026-02-01
```

Exit status: 0

```text
# Receivables matching report — SYNTHETIC (Northbeam Pantry Co., invented)

> PREP ONLY. Muse-assisted prototype on invented data. Not Mohammed Ibrahim Memon's
> Claude run, not graded evidence, not Copperleaf, not real data.
> Nothing here is sent to a customer; a person reviews and signs.

As of: 2026-02-01

## Control check

- Payments total: 3100.00
- Matched: 2300.00
- Needs a person: 800.00
- Reconciles (matched + needs-person = payments): True
- Open balance after matching: 750.00

## Decisions

| Payment | Verdict | Invoice | Amount | Reason |
| --- | --- | --- | ---: | --- |
| PAY-9900 | matched | INV-4900 | 1200.00 | exact reference, amount and customer |
| PAY-9901 | matched | INV-4902 | 300.00 | human-confirmed part-payment (confirmed_by=rehearsal-human) |
| PAY-9902 | matched | INV-4901 | 800.00 | exact reference, amount and customer |
| PAY-9903 | needs_person | INV-4901 | 800.00 | invoice already settled — possible duplicate, person decides refund vs credit |

## Open invoices

| Invoice | Customer | Balance | Due | Days overdue | Bucket |
| --- | --- | ---: | --- | ---: | --- |
| INV-4902 | C099 | 150.00 | 2026-01-22 | 10 | 1-30 days overdue |
| INV-4903 | C099 | 600.00 | 2026-02-10 | -9 | not yet due |

## What a person still decides

- PAY-9903 (800.00): invoice already settled — possible duplicate, person decides refund vs credit.
```
