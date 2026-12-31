# Receivables matching prototype — synthetic rehearsal

> **PREP ONLY — Muse-assisted, invented data.** Northbeam Pantry Co. and
> Example Deli were made up for rehearsal (see `../SYNTHETIC-DATASET.md`).
> This is **not** Mohammed Ibrahim Memon's Claude run, **not** graded evidence, **not**
> Copperleaf data, and **not** real H&H Emporium or customer data. Do not
> copy its numbers or output into any step `work/` folder. Its job is to let
> Mohammed Ibrahim Memon see — and test — what a conservative matching worker should do
> *before* he runs the real job in Claude on the Copperleaf files.

![Matching flow](assets/matching-flow.svg)

## What it proves (and what it does not)

Proves, on synthetic data with 16 passing tests: exact matches settle,
duplicates and reference-less payments are held for a person, a part-payment
is applied only from an explicit human confirmation, and every run reconciles
(matched + needs-a-person = payments total).

Does **not** prove: that any bootcamp step is done, that Mohammed Ibrahim Memon has run
anything in Claude, or that these rules match Copperleaf's policy. In the real
run every rule is verified against the Copperleaf handbook section in force
and every figure is traced to a source row.

## Run it (Python 3, standard library only — nothing to install)

From this folder:

```text
python3 -m unittest discover -s tests -v
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --as-of 2026-02-01
python3 src/receivables.py --invoices data/invoices.csv --payments data/payments.csv --confirmations data/confirmations.csv --as-of 2026-02-01
```

Expected headline results (rehearsal arithmetic, `../SYNTHETIC-DATASET.md`):

| Run | Payments | Matched | Needs a person | Open balance |
| --- | ---: | ---: | ---: | ---: |
| No confirmation | 3,100 | 2,000 | 1,100 | 1,050 (450 + 600) |
| PAY-9901 human-confirmed as part-payment of INV-4902 | 3,100 | 2,300 | 800 (duplicate only) | 750 (150 + 600) |

Sample outputs are in `sample-output/` (Markdown + JSON, both runs). Actual
test output is recorded in `docs/TEST-RESULTS.md`.

## Layout

| Path | What |
| --- | --- |
| `src/receivables.py` | Matcher, aging, report renderer, CLI |
| `tests/test_receivables.py` | 16 unit tests (canonical dataset + edge cases) |
| `data/` | Invented Northbeam CSVs + provenance note |
| `docs/DESIGN.md` | Rules, authority boundary, failure modes |
| `docs/CARLO-RUNBOOK.md` | How Mohammed Ibrahim Memon converts this rehearsal into his real Claude run |
| `docs/TEST-RESULTS.md` | Recorded test run (command, environment, output) |
| `assets/matching-flow.svg` | Flow diagram (also as Mermaid in `docs/DESIGN.md`) |
| `sample-output/` | Generated reports for both rehearsal runs |

## Authority boundary

The worker drafts; a person signs. It never emails a customer, never applies
a duplicate, never invents an allocation for a reference-less payment, and
never writes off or credits anything. Those decisions arrive as explicit
human input (`data/confirmations.csv` shows the shape) or stay on the
needs-a-person list.
