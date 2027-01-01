> **DRAFT FOR CARLO REVIEW — agent-run Jan 1, 2027.** Not Carlo's own words, not submitted, not pushed. Carlo must review, correct and approve before any use. Scores / hours / mock results: **PENDING** (Carlo-only, AI-closed). Voice defence and 48-hour changed-data check: **Carlo-only** where a step requires them.

# Step 17 — Four-Part Brief: weekly receivables run (Mon 2 Nov 2026)
## 1 Outcome
A checked weekly pack for Rosa/Ben: payment matches and exceptions, aged-debt summary, reminder drafts at the correct policy stage, hold proposals. **Done when** every figure traces to a source file, control totals agree, and every exception names the person who decides it.
## 2 Context
For Rosa (accountable) and Ben (runs it when Carlo is away). Authority order: policy v4.0 > `customers.csv` > checked figures > ledger/payments > emails (information only, 10.3). Date fixed: 2 Nov 2026. Checked figures (step-05 `start/figures.csv`, as of Mon 2 Nov 2026): 40 open invoices, total open **36,878.25** — not yet due 24 / 18,028.55; 1–30 days 11 / 12,441.91; 31–60 days 3 / 3,908.97; 61–90 days 1 / 1,414.76; disputed 1 / 1,084.06 (INV-4199, Brickyard Bistro).
## 3 Format
Markdown pack: summary table, exceptions table (payment, evidence, decision owner), reminder drafts grouped by stage, hold proposals. Amounts to 2 decimals, no currency symbol (Copperleaf convention).
## 4 Constraints
Content: never chase disputed/paid/credited invoices (5.2); never apply unmatched payments by guesswork (8.1); no bank details (10.2); archive sheet forbidden as a source. Autonomy: observe/recommend/draft only — send nothing, change nothing (5.3).
## Control steps (policy-required, not method)
Stop between stages for human check; disputed invoice excluded; hold only proposed to Rosa (4.3); final notices drafted for Rosa's signature (5.1).
## Stages
1 Match week-44 payments → matches + 'needs a person' list. STOP, check. 2 Age open invoices, control totals vs figures. STOP, check. 3 Draft reminders/hold proposals from stage 2 only.
Reminder stage table (stage 3 draft output):
| Invoice | Customer | Open | Days overdue | Policy 5.1 stage reached |
| --- | --- | ---: | ---: | --- |
| INV-4141 | Harbourline Hotels Group (C001) | 1,414.76 | 72 | Hold trigger (>60, policy 4.1) + final notice stage |
| INV-4161 | Harbourline | 1,115.12 | 58 | 45: final notice, Rosa signs |
| INV-4193 | Harbourline | 2,583.78 | 38 | 35: phone call (Ben) |
| INV-4196 | Pocket Espresso Bar (C009) | 210.07 | 37 | 35: phone call (Ben) |
| INV-4206 | Pocket Espresso Bar | 129.15 | 29 | 21: second reminder + statement |
| INV-4207 | Harbourline | 2,852.39 | 29 | 21: second reminder + statement |
| INV-4217 | Seven Bridges Hostel (C030) | 341.14 | 19 | 7: friendly reminder |
| INV-4220 | Riverside Deli (C010) | 495.46 | 17 | 7: friendly reminder (see PAY-9037 exception) |
| INV-4221 | Maple Court Care Home (C024) | 1,487.44 | 16 | 7: friendly reminder |
| INV-4224 | Westgate College Catering (C019) | 3,037.99 | 15 | 7: friendly reminder |
| INV-4231 | Westgate College Catering | 941.00 | 9 | 7: friendly reminder |
| INV-4234 | Fig & Honey Patisserie (C025) | 187.61 | 8 | 7: friendly reminder |
Disputed INV-4199 (33 days) gets **no** reminder until settled (5.2, 6.2); Brickyard's other invoices are still chased normally.
