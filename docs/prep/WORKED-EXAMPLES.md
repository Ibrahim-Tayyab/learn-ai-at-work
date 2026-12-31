# Worked example artifacts — synthetic Northbeam rehearsal (prep only)

> **PREP ONLY — NOT GRADED EVIDENCE.** Every artifact below is a Muse-made
> rehearsal on the invented Northbeam Pantry Co. dataset
> (`SYNTHETIC-DATASET.md`), showing the shape and standard of each kind of
> deliverable. Mohammed Ibrahim Memon does not copy these into step `work/` folders. In the
> real run he produces the Copperleaf version in Claude, checks it against
> the Copperleaf sources, and records his own verdicts. Blanks marked
> `[Carlo: …]` are decisions only he makes.

## 1. Payment matching table (shape of step 03 `payment-matches.csv`)

| Payment | Amount | Invoice | Status | Evidence |
| --- | ---: | --- | --- | --- |
| PAY-9900 | 1,200 | INV-4900 | Matched | Reference + amount agree |
| PAY-9901 | 300 | — | Needs a person | No reference; amount matches no open invoice |
| PAY-9902 | 800 | INV-4901 | Matched | Reference + amount agree |
| PAY-9903 | 800 | INV-4901 | Needs a person | Duplicate of PAY-9902; invoice already settled |

Control totals first in the summary: payments 3,100 = matched 2,000 +
needs-a-person 1,100. Open after matches 1,050 (INV-4902 450 overdue,
INV-4903 600 not due). The worker drafts; a person decides the two
exceptions. Nothing is sent to Example Deli.

## 2. One-page summary for the manager (shape of steps 03/06)

**Week in one line:** 3,100 received, 2,000 matched cleanly, 1,100 needs a
person, 1,050 still open.
**Needs a person:** PAY-9901 (300, no reference — ask the customer or check
the remittance advice) and PAY-9903 (800 duplicate — refund or credit is a
person's call). **Watch:** INV-4902 is 450 and 10 days overdue; reminder
draft prepared, unsent, for sign-off. **Checked:** totals re-added from the
payment rows; each match traced to its invoice row; open balance walked
from 3,050. `[Carlo: recommendation and who decides]`

## 3. Four-part brief (shape of step 17 `brief.md`)

- **Outcome:** a weekly receivables pack the finance manager can sign off
  in ten minutes: control totals, matches, exceptions needing a person,
  aged open balance, draft reminders (unsent).
- **Inputs:** this week's payments file, open invoices, credit policy in
  force, last week's checked figures. Nothing else; archived sheets are
  out of scope.
- **Limits:** draft only — never send, pay, delete or contact a customer;
  never apply a payment without a reference match; escalate duplicates,
  part-payments and anything over the approval threshold.
- **Checks:** payments total reconciles (matched + needs-a-person);
  every match cites its invoice row; open balance walks from last week's
  checked figure; policy claims quote their section; exceptions listed,
  never silently dropped. `[Carlo: what "good" looks like this week]`

## 4. Review contract, written before the run (shape of step 18)

Committed before the run it judges; never edited afterwards to fit the
result. Pass lines, rehearsal values: (1) control totals reconcile to the
cent; (2) a sample of matches traced row-by-row to source, zero mismatches;
(3) every exception from the raw file appears in needs-a-person, none
invented; (4) every policy statement quotes a section in force, superseded
rules absent. Verdict is Mohammed Ibrahim Memon's: pass, or fix-and-rerun with the finding
logged. `[Carlo: sample size and verdict]`

## 5. Authority envelope (shape of step 19)

| Action | Rung | Limit / escalation |
| --- | --- | --- |
| Match payment with agreeing reference + amount | Worker alone | Logged; totals must reconcile |
| Draft reminder for overdue invoice | Worker drafts, person signs | Never sent by the worker |
| Apply unreferenced or part-payment | Person decides | Worker presents evidence only |
| Refund a duplicate payment | Person only | Worker never pays |
| Put account on credit hold | Person decides | Worker flags >60 days / >10% over limit with the rule quoted |
| Write off a balance | Person only, above threshold owner approves | Worker prepares the case file |

## 6. Governance record extract (shape of step 22)

Data in: fictional/synthetic files only; real customer data never enters
the apps or this public fork. Knowledge owners named per concept, with
version and review date; superseded versions archived and marked not in
force. Sign-off points: reminders, holds, refunds, write-offs. First-hour
plan if the worker misbehaves: pause the job, keep the raw output, log what
happened, tell the accountable owner, rerun only after the fix is checked.
`[Carlo: owners and re-check date from the real run]`

## 7. Incident note (shape of step 23)

**What happened (rehearsal):** a run applied the duplicate PAY-9903 as a
second settlement of INV-4901, understating open balance by 800.
**Diagnosis from the record:** the brief said "match by reference" without
"invoice still open", so the duplicate matched a settled invoice.
**One fix:** add the still-open condition to the brief and a duplicate
check to the review contract. **Rerun:** same inputs; PAY-9903 now lands in
needs-a-person; totals reconcile 2,000 + 1,100 = 3,100; open 1,050.
Raw wrong output kept, dated correction added — never edited in place.
`[Carlo: the real incident, fix and verdict from his own run]`
