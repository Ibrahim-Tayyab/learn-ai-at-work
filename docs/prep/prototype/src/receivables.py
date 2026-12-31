"""Synthetic receivables matching prototype (Northbeam Pantry Co., invented).

PREP ONLY — Muse-assisted, synthetic data. This is NOT Mohammed Ibrahim Memon's Claude run,
NOT graded evidence, and NOT Copperleaf or real customer data.

Design rule that matters most: the matcher is conservative. It auto-matches
only an exact reference + exact amount + same customer against a still-open
invoice. Everything else — no reference, duplicate, part-payment, overpayment,
mismatch — goes to a person. A part-payment is applied only when a human
confirmation is supplied as an explicit input row. The worker never sends
anything to a customer; it only drafts a decision list for a person to sign.
"""
from __future__ import annotations

import csv
import json
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


def money(value: str) -> Decimal:
    try:
        amount = Decimal(str(value).strip())
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"invalid amount: {value!r}") from exc
    if amount <= 0:
        raise ValueError(f"amount must be positive: {value!r}")
    if amount != amount.quantize(Decimal("0.01")):
        raise ValueError(f"amount has more than 2 decimal places: {value!r}")
    return amount


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(str(value).strip())
    except ValueError as exc:
        raise ValueError(f"invalid ISO date: {value!r}") from exc


@dataclass
class Invoice:
    invoice_id: str
    customer_id: str
    customer_name: str
    amount: Decimal
    due_date: date
    balance: Decimal = field(init=False)

    def __post_init__(self) -> None:
        self.balance = self.amount


@dataclass
class Payment:
    payment_id: str
    customer_id: str
    amount: Decimal
    reference: str  # invoice id, or "" when the payer gave none
    received_date: date


@dataclass
class Confirmation:
    """A human decision, supplied as data — never inferred by the matcher."""
    payment_id: str
    invoice_id: str
    confirmed_by: str


@dataclass
class Decision:
    payment_id: str
    verdict: str  # "matched" | "needs_person"
    invoice_id: str
    amount: Decimal
    reason: str


def _check_unique(ids: list[str], label: str) -> None:
    seen: set[str] = set()
    for i in ids:
        if not i:
            raise ValueError(f"empty {label} id")
        if i in seen:
            raise ValueError(f"duplicate {label} id: {i}")
        seen.add(i)


def load_invoices(path: Path) -> list[Invoice]:
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    invoices = [
        Invoice(
            invoice_id=r["invoice_id"].strip(),
            customer_id=r["customer_id"].strip(),
            customer_name=r["customer_name"].strip(),
            amount=money(r["amount"]),
            due_date=parse_date(r["due_date"]),
        )
        for r in rows
    ]
    _check_unique([i.invoice_id for i in invoices], "invoice")
    return invoices


def load_payments(path: Path) -> list[Payment]:
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    payments = [
        Payment(
            payment_id=r["payment_id"].strip(),
            customer_id=r["customer_id"].strip(),
            amount=money(r["amount"]),
            reference=(r.get("reference") or "").strip(),
            received_date=parse_date(r["received_date"]),
        )
        for r in rows
    ]
    _check_unique([p.payment_id for p in payments], "payment")
    return payments


def load_confirmations(path: Path | None) -> list[Confirmation]:
    if path is None:
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    confirmations = [
        Confirmation(
            payment_id=r["payment_id"].strip(),
            invoice_id=r["invoice_id"].strip(),
            confirmed_by=r["confirmed_by"].strip(),
        )
        for r in rows
    ]
    for c in confirmations:
        if not c.confirmed_by:
            raise ValueError(f"confirmation for {c.payment_id} has no confirmed_by")
    _check_unique([c.payment_id for c in confirmations], "confirmation payment")
    return confirmations


def match(invoices: list[Invoice], payments: list[Payment],
          confirmations: list[Confirmation] | None = None) -> list[Decision]:
    """Apply payments in file order. Deterministic; no guessing."""
    confirmations = confirmations or []
    by_id = {i.invoice_id: i for i in invoices}
    confirmed = {c.payment_id: c for c in confirmations}
    payment_ids = {p.payment_id for p in payments}
    for c in confirmations:
        if c.payment_id not in payment_ids:
            raise ValueError(f"confirmation names unknown payment: {c.payment_id}")
        if c.invoice_id not in by_id:
            raise ValueError(f"confirmation names unknown invoice: {c.invoice_id}")

    decisions: list[Decision] = []
    for p in payments:
        conf = confirmed.get(p.payment_id)
        if conf is not None:
            inv = by_id[conf.invoice_id]
            if inv.customer_id != p.customer_id:
                decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id,
                                          p.amount, "confirmed invoice belongs to a different customer"))
            elif p.amount > inv.balance:
                decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id,
                                          p.amount, "confirmed amount exceeds open balance (overpayment)"))
            elif inv.balance == 0:
                decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id,
                                          p.amount, "confirmed invoice is already settled"))
            else:
                inv.balance -= p.amount
                kind = "full" if inv.balance == 0 else "part"
                decisions.append(Decision(
                    p.payment_id, "matched", inv.invoice_id, p.amount,
                    f"human-confirmed {kind}-payment (confirmed_by={conf.confirmed_by})"))
            continue

        if not p.reference:
            decisions.append(Decision(p.payment_id, "needs_person", "", p.amount,
                                      "no reference given — a person must identify it"))
            continue
        inv = by_id.get(p.reference)
        if inv is None:
            decisions.append(Decision(p.payment_id, "needs_person", p.reference, p.amount,
                                      "reference names an unknown invoice"))
        elif inv.customer_id != p.customer_id:
            decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id, p.amount,
                                      "customer mismatch"))
        elif inv.balance == 0:
            decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id, p.amount,
                                      "invoice already settled — possible duplicate, person decides refund vs credit"))
        elif p.amount != inv.balance:
            decisions.append(Decision(p.payment_id, "needs_person", inv.invoice_id, p.amount,
                                      f"amount {p.amount} does not equal open balance {inv.balance}"))
        else:
            inv.balance = Decimal("0")
            decisions.append(Decision(p.payment_id, "matched", inv.invoice_id, p.amount,
                                      "exact reference, amount and customer"))
    return decisions


def aging_bucket(days_overdue: int) -> str:
    if days_overdue <= 0:
        return "not yet due"
    if days_overdue <= 30:
        return "1-30 days overdue"
    if days_overdue <= 60:
        return "31-60 days overdue"
    return "over 60 days overdue"


def summarise(invoices: list[Invoice], payments: list[Payment],
              decisions: list[Decision], as_of: date) -> dict:
    payments_total = sum((p.amount for p in payments), Decimal("0"))
    matched_total = sum((d.amount for d in decisions if d.verdict == "matched"), Decimal("0"))
    needs_total = sum((d.amount for d in decisions if d.verdict == "needs_person"), Decimal("0"))
    # Control check: every payment accounted for exactly once.
    assert len(decisions) == len(payments), "a payment has no decision"
    assert matched_total + needs_total == payments_total, "reconciliation failed"
    open_invoices = [i for i in invoices if i.balance > 0]
    return {
        "as_of": as_of.isoformat(),
        "payments_total": str(payments_total),
        "matched_total": str(matched_total),
        "needs_person_total": str(needs_total),
        "reconciles": matched_total + needs_total == payments_total,
        "open_balance": str(sum((i.balance for i in open_invoices), Decimal("0"))),
        "open_invoices": [
            {
                "invoice_id": i.invoice_id,
                "customer_id": i.customer_id,
                "balance": str(i.balance),
                "due_date": i.due_date.isoformat(),
                "days_overdue": (as_of - i.due_date).days,
                "bucket": aging_bucket((as_of - i.due_date).days),
            }
            for i in sorted(open_invoices, key=lambda x: x.due_date)
        ],
        "decisions": [
            {"payment_id": d.payment_id, "verdict": d.verdict, "invoice_id": d.invoice_id,
             "amount": str(d.amount), "reason": d.reason}
            for d in decisions
        ],
    }


def render_markdown(summary: dict) -> str:
    lines = [
        "# Receivables matching report — SYNTHETIC (Northbeam Pantry Co., invented)",
        "",
        "> PREP ONLY. Muse-assisted prototype on invented data. Not Mohammed Ibrahim Memon's",
        "> Claude run, not graded evidence, not Copperleaf, not real data.",
        "> Nothing here is sent to a customer; a person reviews and signs.",
        "",
        f"As of: {summary['as_of']}",
        "",
        "## Control check",
        "",
        f"- Payments total: {summary['payments_total']}",
        f"- Matched: {summary['matched_total']}",
        f"- Needs a person: {summary['needs_person_total']}",
        f"- Reconciles (matched + needs-person = payments): {summary['reconciles']}",
        f"- Open balance after matching: {summary['open_balance']}",
        "",
        "## Decisions",
        "",
        "| Payment | Verdict | Invoice | Amount | Reason |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for d in summary["decisions"]:
        lines.append(f"| {d['payment_id']} | {d['verdict']} | {d['invoice_id'] or '—'} "
                     f"| {d['amount']} | {d['reason']} |")
    lines += ["", "## Open invoices", "",
              "| Invoice | Customer | Balance | Due | Days overdue | Bucket |",
              "| --- | --- | ---: | --- | ---: | --- |"]
    for i in summary["open_invoices"]:
        lines.append(f"| {i['invoice_id']} | {i['customer_id']} | {i['balance']} "
                     f"| {i['due_date']} | {i['days_overdue']} | {i['bucket']} |")
    lines += ["", "## What a person still decides", ""]
    pending = [d for d in summary["decisions"] if d["verdict"] == "needs_person"]
    if pending:
        for d in pending:
            lines.append(f"- {d['payment_id']} ({d['amount']}): {d['reason']}.")
    else:
        lines.append("- Nothing outstanding.")
    lines.append("")
    return "\n".join(lines)


def run(invoices_csv: Path, payments_csv: Path, as_of: date,
        confirmations_csv: Path | None = None) -> dict:
    invoices = load_invoices(invoices_csv)
    payments = load_payments(payments_csv)
    confirmations = load_confirmations(confirmations_csv)
    decisions = match(invoices, payments, confirmations)
    return summarise(invoices, payments, decisions, as_of)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--invoices", required=True)
    ap.add_argument("--payments", required=True)
    ap.add_argument("--confirmations")
    ap.add_argument("--as-of", required=True, help="ISO date, e.g. 2026-02-01")
    ap.add_argument("--out-md")
    ap.add_argument("--out-json")
    args = ap.parse_args()

    result = run(Path(args.invoices), Path(args.payments), parse_date(args.as_of),
                 Path(args.confirmations) if args.confirmations else None)
    report = render_markdown(result)
    if args.out_md:
        Path(args.out_md).write_text(report, encoding="utf-8")
    if args.out_json:
        Path(args.out_json).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(report)
