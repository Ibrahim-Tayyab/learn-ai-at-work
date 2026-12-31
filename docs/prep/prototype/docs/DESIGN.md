# Design — conservative receivables matching (synthetic prototype)

> PREP ONLY, Muse-assisted, invented Northbeam data. Not Mohammed Ibrahim Memon's Claude run,
> not graded evidence, not Copperleaf policy. See `../README.md`.

## Principle

A matching worker earns trust by refusing to guess. Auto-match is allowed in
exactly one situation; everything else is routed to a person with a reason.
A tidy report that does not reconcile is wrong, however plausible it looks.

## Flow

```mermaid
flowchart TD
    A[Invoices CSV] --> C[Validate: unique ids, positive 2dp money, ISO dates]
    B[Payments CSV] --> C
    C --> D{Human confirmation row<br/>for this payment?}
    D -- yes --> E{Same customer and<br/>amount within open balance?}
    E -- yes --> F[Apply full or part-payment<br/>record confirmed_by]
    E -- no --> G[Needs a person<br/>with reason]
    D -- no --> H{Reference present,<br/>known invoice, same customer,<br/>still open, exact amount?}
    H -- yes, all --> I[Matched: settle invoice]
    H -- any no --> G
    F --> J[Control check: matched + needs-person = payments total]
    I --> J
    G --> J
    J --> K[Report: decisions, open invoices, aging<br/>draft only — a person reviews and signs]
```

The same diagram as a standalone asset: `../assets/matching-flow.svg`.

## Rules (each one is a test)

1. **Exact match only.** Reference + amount + customer must all agree with a
   still-open invoice; the invoice settles to zero.
2. **No reference, no allocation** — even if the amount happens to fit an open
   invoice. Amount-coincidence matching is how money lands on the wrong debt.
3. **Duplicate held.** A second exact payment against a settled invoice is
   never re-applied; a person decides refund vs credit.
4. **Part-payment needs a human.** It is applied only from an explicit
   confirmation row naming payment, invoice and `confirmed_by`. The matcher
   never infers one.
5. **Overpayment / mismatch held**, balance untouched — no silent rounding,
   no partial application of an unconfirmed amount.
6. **Unknown reference / customer mismatch held** with the reason recorded.
7. **Validation fails loudly:** duplicate or empty ids, non-positive amounts,
   more than 2 decimal places, bad dates, confirmations naming unknown
   payments/invoices or missing `confirmed_by`.
8. **Reconciliation is an assertion, not a hope:** every payment gets exactly
   one decision and matched + needs-a-person must equal the payments total,
   or the run raises instead of reporting.
9. **Money is `Decimal`, never float.** Dates are ISO; aging buckets are
   not-yet-due / 1–30 / 31–60 / over-60 days overdue as of a stated date.

## Authority boundary

Draft-only. The prototype sends nothing, writes off nothing, credits nothing,
and changes no source file. Human decisions enter as data
(`confirmations.csv`) so they are auditable — who confirmed what is in the
report, not buried in a chat.

## Failure modes this design is rehearsing for

- The duplicate that looks like income (PAY-9903) inflating matched totals.
- The reference-less payment (PAY-9901) quietly allocated by amount.
- A part-payment reported as settled, hiding the remaining 150.
- Totals that "look right" without reconciling to the payments file.
- In the real Copperleaf run: superseded policy rules (old terms, archived
  sheets) applied as if current — the prototype has no policy rules at all,
  deliberately; Mohammed Ibrahim Memon verifies policy against the handbook in force and
  quotes the section. Nothing here substitutes for that check.

## Limits

Single currency, no tax/credit-note documents, no multi-invoice allocation
of one payment, file order is application order, no persistence. Those are
scope choices for a rehearsal prototype, not claims about the real job.
