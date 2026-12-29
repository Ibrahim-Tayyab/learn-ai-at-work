# Synthetic data — Northbeam Pantry Co. (invented)

PREP ONLY. Every row here was invented for rehearsal (see
`../SYNTHETIC-DATASET.md` for the arithmetic). Customer `C099` "Example Deli",
invoices `INV-4900`…`INV-4903`, payments `PAY-9900`…`PAY-9903`. Not Copperleaf,
not H&H Emporium, not real data. Never submit these numbers.

- `invoices.csv` — initial open 3,050 (1,200 + 800 + 450 + 600).
- `payments.csv` — total 3,100; exact matches 2,000; needs-a-person 1,100.
- `confirmations.csv` — one explicit human decision: PAY-9901 (300, no
  reference) confirmed as a part-payment of INV-4902. Without this file the
  matcher leaves PAY-9901 for a person; with it, INV-4902 falls to 150 and
  open balance to 750. The duplicate PAY-9903 is never auto-applied.
