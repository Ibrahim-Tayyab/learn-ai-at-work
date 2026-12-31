# Mohammed Ibrahim Memon runbook — from this rehearsal to your real run

> PREP ONLY. This prototype was built with Muse's help on invented data so
> you can learn the shape. It is not your Claude run and not evidence. Your
> graded work starts when *you* run the official step in Claude on the
> Copperleaf files and check it yourself.

## 1. Rehearse here first (15 minutes, slow-laptop friendly)

One window open, other apps closed. From `docs/prep/prototype/`:

```text
python3 -m unittest discover -s tests -v
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --as-of 2026-02-01
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --confirmations data/confirmations.csv --as-of 2026-02-01
```

Check with your own arithmetic before reading the answers: payments 3,100;
matched 2,000 without confirmation, 2,300 with; open 1,050 then 750. If a
number surprises you, find why in `data/` — that habit *is* the bootcamp skill.

Questions to be able to answer out loud (defence rehearsal, your own words):
Why is PAY-9903 not income? Why can't PAY-9901 be allocated by amount alone?
What proves no payment was counted twice or dropped? Who decides refund vs
credit, and why not the worker?

## 2. Then close this folder and do the real step

1. Read the official step README ("What you will make" + checklist) — it wins
   over anything in `docs/prep/`.
2. Run the job in your Claude project/chat on the Copperleaf files, using the
   official prompt. Do not paste Northbeam numbers anywhere.
3. Check before keeping: re-do totals, trace figures to source rows, trace
   policy claims to the handbook section in force (superseded rules are
   traps), label assumptions. Log checks in the step's `work/my-checks.md`
   and fill in Result yourself.
4. Save deliverables in the step's `work/`, write `NOTES.md` in your own
   words (route, hours, Check-yourself scores AI-closed, reflections).
5. Commit and push naming the step. Tag only at a milestone end, after the
   gate in `../CONVERSION-CHECKLIST.md` passes.

## 3. What only you can supply

- Claude route (free vs paid) and your Step 00 decision.
- Your check verdicts, hours, scores, reflections, defence recordings in
  your own voice (steps 9/16/20/23 ≤5 min, 24 ≤10 min).
- Admin: submission form link (upstream `SUBMITTING.md` still TODO) and
  Jan 3 PCAO-F batch/time confirmation.
- Capstone job choice and service-to-sell price; 48-hour changed-data
  availability after milestone 6.

Nothing in this folder reduces that list — it only means you start each step
knowing what good looks like.
