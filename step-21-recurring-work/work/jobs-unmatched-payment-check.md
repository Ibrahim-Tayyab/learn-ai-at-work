> **DRAFT FOR CARLO REVIEW — agent-run Jan 1, 2027.** Not Carlo's own words, not submitted, not pushed. Carlo must review, correct and approve before any use. Scores / hours / mock results: **PENDING** (Carlo-only, AI-closed). Voice defence and 48-hour changed-data check: **Carlo-only** where a step requires them.

# Job sheet — Unmatched-payment check (event-triggered)
Trigger: a payment arrives that matches no invoice exactly. Inputs: payment row, ledger, customers.csv, case file. Output: proposed match with evidence OR unallocated entry for Ben — never applied. Checker: Ben. Failure shows as payment marked applied without Ben's decision.
Test case PAY-9043 (3 Nov, 'Harbour Line Hotels', 1,414.76, ref 'HARBOURLINE OCT'): amount equals INV-4141 (Harbourline, 72 days overdue) but payer name differs and reference is not an invoice number → propose with evidence / hold unallocated for Ben; never apply. Case-file entry below.
