# Synthetic rehearsal dataset — Northbeam Pantry Co. (invented, prep only)

> **PREP ONLY — NOT GRADED EVIDENCE, NOT COPPERLEAF, NOT REAL DATA.**
> Northbeam Pantry Co. and Example Deli were invented from scratch for
> rehearsal so Mohammed Ibrahim Memon can practise matching arithmetic and checks without
> touching Copperleaf's answers or any real H&H Emporium data. Never submit
> these numbers. In the real run every figure is traced to the Copperleaf
> source files. The record shapes (`C099`, `INV-4900`, `PAY-9900`) follow
> the bootcamp's own made-up-example convention in its step READMEs.

## Invoices (Example Deli, customer C099)

| Invoice | Amount |
| --- | ---: |
| INV-4900 | 1,200 |
| INV-4901 | 800 |
| INV-4902 | 450 |
| INV-4903 | 600 |
| **Initial open** | **3,050** (= 1,200 + 800 + 450 + 600) |

Step-03-sized rehearsal subset INV-4900…4902 = 2,450.

## Payments

| Payment | Amount | Reference | Rehearsal verdict |
| --- | ---: | --- | --- |
| PAY-9900 | 1,200 | INV-4900 | Matched |
| PAY-9901 | 300 | none | Needs a person (later confirmed in the month-end rehearsal as a part-payment of INV-4902) |
| PAY-9902 | 800 | INV-4901 | Matched |
| PAY-9903 | 800 | INV-4901 | Duplicate — needs a person |
| **Total** | **3,100** | | Matched 2,000; needs-a-person 1,100 |

Control check: 2,000 + 1,100 = 3,100, so every payment is accounted for
exactly once. A matching run that does not reconcile to the payments total
is wrong, however tidy it looks.

## Open balance walk

- After the two matches: open = INV-4902 450 (10 days overdue in the
  rehearsal) + INV-4903 600 (not yet due) = **1,050**.
- After PAY-9901 is confirmed by a person as a part-payment of INV-4902:
  INV-4902 balance = 450 − 300 = 150; open = 150 + 600 = **750**.
- PAY-9903 (duplicate 800) is never applied by the worker; a person decides
  refund vs. credit, and only a person sends anything to the customer.

## Policy rehearsal values

The worked examples mirror the *structure* of a receivables policy (30-day
terms; credit hold when more than 60 days overdue or more than 10% over the
credit limit; reminder ladder at 7/21/35/45/60 days; approval thresholds
for write-offs and credit notes). In the real run Mohammed Ibrahim Memon verifies every rule
against the actual Copperleaf policy section in force and quotes the
section. Superseded rules (old 45-day terms, old 90-day rule, an archived
credit-limit sheet) are traps in the real files: they are never applied,
and a summary that uses them fails its check.
