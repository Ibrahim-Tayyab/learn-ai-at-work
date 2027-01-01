> **DRAFT FOR CARLO REVIEW — agent-run Jan 1, 2027.** Not Carlo's own words, not submitted, not pushed. Carlo must review, correct and approve before any use. Scores / hours / mock results: **PENDING** (Carlo-only, AI-closed). Voice defence and 48-hour changed-data check: **Carlo-only** where a step requires them.

# Step 23 — Incident: Monday credit check, 2 Nov 2026 (draft diagnosis)
**Stop:** hold all drafts unsent; nothing was sent in the failed run ✔.
**Ran vs worked:** run completed, no errors (07:42–07:49) — but result was wrong.
**Diagnosis (from task record):** brief said 'credit-limit sheet and payment terms on file' → worker chose `archive/credit-limits-2025.csv` (45-day terms, old limits), a superseded source. Policy 3.2 + Appendix A forbid this. Cause = brief + inputs (ambiguous source, archive reachable as if current); not capacity or task fit.
**Damage in output:** Lantern Room false hold (6,484.91 vs archive 5,600 = 115.8%; current limit 7,000 = 92.6%, no hold). Harbourline real hold missed (INV-4141 72 days at 30-day terms, >60 policy 4.1; run said 57 days at 45-day terms, 'no invoice >60'). Reminders 6 claimed vs 12 actually due; every stage understated by 15 days.
**One fix (one lever — brief/inputs):** brief names authority order and forbids archive; archive labelled superseded / removed from worker scope. Rerun same inputs.
**Rerun result:** see `rerun-output.md`. **Workflow change (lasting):** fix moved into brief template + KSoR concept 1/2 + role-contract change log; checker compares totals and hold triggers every run.
