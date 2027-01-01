# DRAFT FOR CARLO REVIEW — agent-run Jan 1

> **Status: DRAFT, NOT GRADED EVIDENCE, NOT SENT.** Step 09: One Setup for the Month-End. Official deliverable this drafts: `work/month-end/instructions.md`. Sources: `copperleaf/` files, `step-05-behind-the-screen/start/figures.csv` (checked-figures stand-in, as of Monday 2 November 2026), credit-and-collections policy v4.0 (effective 1 March 2026). Carlo must verify, redo/approve in his own run, and fill every PENDING item before any submission. Scores/hours: **PENDING — not invented.**

# Standing instructions — month-end receivables report (draft)

Inputs: `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, policy v4.0, `work/month-end/corrections.csv`.
Rules: apply a payment only when payer, reference and amount match an open invoice (or a corrections.csv row a person confirmed); part-payments leave the remainder open; overpayments/unmatched go to unallocated, never guessed (8.1); duplicates and already-paid references stay unallocated; disputed invoices shown separately, never chased (6.2); bands by days overdue at run date; hold list by policy 4.1 only. Output `october-report.md` with run date/inputs at top. Never send anything; list "needs a person" items and stop.
Script draft: Carlo's Claude writes `build_report.py` to these instructions; Carlo checks it by results (below), not by reading code. Agent did not create the .py (markdown-only task) — PENDING.
