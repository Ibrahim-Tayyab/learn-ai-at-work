# NOTES DRAFT — B1 AI at Work prep prototype

> **DRAFT FOR MOHAMMED IBRAHIM MEMON REVIEW — prep notes only, not a step NOTES.md and not
> graded evidence.** Based only on the real run in `RUN-LOG-DEC31.md`
> (2026-12-31 (Asia/Karachi, early morning PKT), fork main `a2b9c78`).

- Verified behaviour: 16 unit tests; synthetic Northbeam receivables matching reconciles (payments 3100 = matched 2000 + needs-a-person 1100 without confirmation; 2300/800 with human-confirmed part-payment). Duplicates, reference-less and mismatched payments are held for a person, never auto-applied.
- How to reproduce: commands and exit statuses are in `RUN-LOG-DEC31.md`;
  run them from the folder shown there. No installs were needed beyond
  Python 3 / Node standard tooling already in this environment.
- Limits: synthetic data only; thresholds/rules are rehearsal defaults, not
  verified against any real handbook, customer, device or account.
- [CARLO: your own notes after reproducing — what you changed, broke or
  questioned, with dates.]
- Next real step: Mohammed Ibrahim Memon does the official step work himself in the step
  folder (own runs, own screenshots, own-voice defence); this draft is only
  preparation for that.
