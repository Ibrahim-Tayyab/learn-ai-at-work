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
