# Prototype verification — synthetic Northbeam (30 Dec 2026)

> PREP ONLY, invented data, not Mohammed Ibrahim Memon's Claude run, not Copperleaf, not evidence.
> Location: `docs/prep/prototype/` (pushed earlier, tag prep-b1-prototype-tested).

- Recorded run in `prototype/docs/TEST-RESULTS.md`: Python 3.12.3 stdlib only,
  `python3 -m unittest discover -s tests -v` → **16 tests OK**.
- Independent arithmetic re-check 30 Dec from `prototype/data/*.csv`:
  invoices 1200+800+450+600=3050; payments 1200+300+800+800=3100.
  Exact matches PAY-9900→INV-4900 (1200) + PAY-9902→INV-4901 (800) = 2000 matched;
  needs-a-person PAY-9901 reference-less 300 + PAY-9903 duplicate 800 = 1100;
  open INV-4902 450 + INV-4903 600 = 1050. Reconciles: 2000+1100=3100.
  With human confirmation PAY-9901→INV-4902 part-payment: matched 2300,
  needs-a-person 800, open 150+600=750. Matches sample-output headlines exactly.
- Rules shown: duplicate/reference-less held, part-payment only on explicit
  human confirmation, worker drafts/person signs, never sends/writes off.
- Does not prove any bootcamp step; Mohammed Ibrahim Memon reruns real job in Claude on Copperleaf.
