"""Tests for the synthetic receivables matcher. Run: python3 -m unittest discover -s tests -v"""
import sys
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from receivables import (Confirmation, Invoice, Payment, aging_bucket, match,
                         money, run, summarise)

DATA = Path(__file__).resolve().parents[1] / "data"
AS_OF = date(2026, 2, 1)


def inv(iid="INV-1", cust="C1", amount="100.00", due=date(2026, 1, 1)):
    return Invoice(iid, cust, "Example", Decimal(amount), due)


def pay(pid="PAY-1", cust="C1", amount="100.00", ref="INV-1"):
    return Payment(pid, cust, Decimal(amount), ref, date(2026, 1, 15))


class CanonicalNorthbeam(unittest.TestCase):
    def test_without_confirmation(self):
        s = run(DATA / "invoices.csv", DATA / "payments.csv", AS_OF)
        self.assertEqual(s["payments_total"], "3100.00")
        self.assertEqual(s["matched_total"], "2000.00")
        self.assertEqual(s["needs_person_total"], "1100.00")
        self.assertTrue(s["reconciles"])
        self.assertEqual(s["open_balance"], "1050.00")  # 450 + 600

    def test_with_human_confirmation(self):
        s = run(DATA / "invoices.csv", DATA / "payments.csv", AS_OF,
                DATA / "confirmations.csv")
        self.assertEqual(s["matched_total"], "2300.00")
        self.assertEqual(s["needs_person_total"], "800.00")  # duplicate only
        self.assertEqual(s["open_balance"], "750.00")  # 150 + 600
        open_ids = {i["invoice_id"]: i for i in s["open_invoices"]}
        self.assertEqual(open_ids["INV-4902"]["balance"], "150.00")
        self.assertEqual(open_ids["INV-4902"]["days_overdue"], 10)
        self.assertEqual(open_ids["INV-4903"]["bucket"], "not yet due")

    def test_duplicate_never_auto_applied(self):
        s = run(DATA / "invoices.csv", DATA / "payments.csv", AS_OF,
                DATA / "confirmations.csv")
        dup = [d for d in s["decisions"] if d["payment_id"] == "PAY-9903"][0]
        self.assertEqual(dup["verdict"], "needs_person")
        self.assertIn("duplicate", dup["reason"])


class MatchingRules(unittest.TestCase):
    def test_exact_match_settles(self):
        invoices, payments = [inv()], [pay()]
        decisions = match(invoices, payments)
        self.assertEqual(decisions[0].verdict, "matched")
        self.assertEqual(invoices[0].balance, Decimal("0"))

    def test_no_reference_needs_person_even_if_amount_fits(self):
        decisions = match([inv()], [pay(ref="")])
        self.assertEqual(decisions[0].verdict, "needs_person")

    def test_unknown_reference(self):
        decisions = match([inv()], [pay(ref="INV-404")])
        self.assertEqual(decisions[0].verdict, "needs_person")
        self.assertIn("unknown", decisions[0].reason)

    def test_customer_mismatch(self):
        decisions = match([inv()], [pay(cust="C2")])
        self.assertEqual(decisions[0].verdict, "needs_person")

    def test_amount_mismatch_not_applied(self):
        invoices = [inv()]
        decisions = match(invoices, [pay(amount="99.99")])
        self.assertEqual(decisions[0].verdict, "needs_person")
        self.assertEqual(invoices[0].balance, Decimal("100.00"))

    def test_overpayment_not_applied(self):
        invoices = [inv()]
        decisions = match(invoices, [pay(amount="100.01")])
        self.assertEqual(decisions[0].verdict, "needs_person")
        self.assertEqual(invoices[0].balance, Decimal("100.00"))

    def test_second_exact_payment_is_duplicate(self):
        decisions = match([inv()], [pay("PAY-1"), pay("PAY-2")])
        self.assertEqual([d.verdict for d in decisions], ["matched", "needs_person"])

    def test_confirmed_part_payment(self):
        invoices = [inv(amount="450.00")]
        decisions = match(invoices, [pay(amount="300.00", ref="")],
                          [Confirmation("PAY-1", "INV-1", "a-human")])
        self.assertEqual(decisions[0].verdict, "matched")
        self.assertEqual(invoices[0].balance, Decimal("150.00"))

    def test_confirmed_overpayment_rejected(self):
        decisions = match([inv()], [pay(amount="150.00", ref="")],
                          [Confirmation("PAY-1", "INV-1", "a-human")])
        self.assertEqual(decisions[0].verdict, "needs_person")

    def test_confirmation_unknown_payment_raises(self):
        with self.assertRaises(ValueError):
            match([inv()], [pay()], [Confirmation("PAY-9", "INV-1", "a-human")])

    def test_every_payment_decided_once_and_reconciles(self):
        invoices = [inv("INV-1"), inv("INV-2", amount="50.00")]
        payments = [pay("PAY-1"), pay("PAY-2", amount="50.00", ref=""),
                    pay("PAY-3", amount="7.00", ref="INV-2")]
        s = summarise(invoices, payments, match(invoices, payments), AS_OF)
        self.assertEqual(len(s["decisions"]), 3)
        self.assertTrue(s["reconciles"])


class ValidationAndAging(unittest.TestCase):
    def test_money_rejects_zero_negative_and_3dp(self):
        for bad in ["0", "-5", "10.005", "abc"]:
            with self.assertRaises(ValueError):
                money(bad)

    def test_aging_buckets(self):
        self.assertEqual(aging_bucket(-1), "not yet due")
        self.assertEqual(aging_bucket(0), "not yet due")
        self.assertEqual(aging_bucket(10), "1-30 days overdue")
        self.assertEqual(aging_bucket(45), "31-60 days overdue")
        self.assertEqual(aging_bucket(61), "over 60 days overdue")


if __name__ == "__main__":
    unittest.main()
