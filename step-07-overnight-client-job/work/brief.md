# DRAFT FOR CARLO REVIEW — agent-run Jan 1

> **Status: DRAFT, NOT GRADED EVIDENCE, NOT SENT.** Step 07: An Overnight Job for a Client. Official deliverable this drafts: `work/brief.md`. Sources: `copperleaf/` files, `step-05-behind-the-screen/start/figures.csv` (checked-figures stand-in, as of Monday 2 November 2026), credit-and-collections policy v4.0 (effective 1 March 2026). Carlo must verify, redo/approve in his own run, and fill every PENDING item before any submission. Scores/hours: **PENDING — not invented.**

# Brief — overnight statement pack (draft, written once; the run reads only this)

**Outcome:** For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, a statement of the account and, where policy §5.1 calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign in the morning.

**Context:** Open invoices/days overdue: `figures.csv`. Customers: `copperleaf/customers.csv`. Policy v4.0 for schedule/stage/section. Disputed invoices: show on statement marked "in dispute", no reminder (6.2). Invoices <7 days overdue: statement only, no reminder.

**Format:** One Markdown file per customer in `work/statement-pack/`, named `<customer_id>-<short-name>.md`, statement first, draft reminder below marked "DRAFT, NOT SENT". Plus `index.md`: control totals first (customers, overdue invoices/total, reminders), then "Needs a person".

**Constraints:** Draft only; send nothing, contact nobody. Use only named files. No contact names/emails/bank details (10.2) — address "Accounts team". Anything that doesn't fit policy goes under "Needs a person", never guessed. Change no file outside `work/statement-pack/`. Final notice signed by Finance Manager (5.1); hold is a proposal for Finance Manager approval, Owner told if limit >10,000 (4.3).
