"""Automated tests for orders / Bao Tam An app (TV2 - Lâm Chí Vĩ)."""

from django.core.management import call_command
from django.middleware.csrf import CsrfViewMiddleware
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin
from lookup.models import PaymentRecord, PolicyCertificate
from orders.models import InsuranceOrder, InsurancePlan


class OrdersBaoTamAnTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_register_requires_terms_and_computes_fee_server_side(self):
        plan = InsurancePlan.objects.get(code="STD_25")
        bad_res = self.rf_post(
            reverse("orders:register"),
            {
                "buyer_name": "Nguyễn Test",
                "buyer_email": "test@example.com",
                "buyer_phone": "0901234567",
                "plan": plan.pk,
                "billing_cycle": "year",
                "insured_name": "Nguyễn Test",
                "insured_dob": "01/01/1998",
                "insured_gender": "Nam",
                "relationship": "Bản thân",
                "insured_id_number": "079098001122",
            },
        )
        self.assertEqual(bad_res.status_code, 200)
        self.assertEqual(InsuranceOrder.objects.count(), 0)

        good_res = self.rf_post(
            reverse("orders:register"),
            {
                "buyer_name": "Nguyễn Test",
                "buyer_email": "test@example.com",
                "buyer_phone": "0901234567",
                "plan": plan.pk,
                "billing_cycle": "year",
                "insured_name": "Nguyễn Test",
                "insured_dob": "01/01/1998",
                "insured_gender": "Nam",
                "relationship": "Bản thân",
                "insured_id_number": "079098001122",
                "agreed_terms": "on",
            },
        )
        order = InsuranceOrder.objects.get()
        self.assertEqual(order.calculated_fee, 1_500_000)
        self.assertEqual(good_res.status_code, 302)
        self.assertEqual(
            good_res["Location"],
            reverse("orders:order_detail", kwargs={"order_code": order.order_code}),
        )

        pay_res = self.rf_post(
            reverse("orders:confirm_payment", kwargs={"order_code": order.order_code})
        )
        self.assertEqual(pay_res.status_code, 302)
        order.refresh_from_db()
        self.assertEqual(order.payment_status, "paid")
        self.assertTrue(PolicyCertificate.objects.filter(cert_number=order.order_code).exists())
        self.assertTrue(PaymentRecord.objects.filter(contract_number=order.order_code).exists())

    def test_csrf_enforced_on_order_register_post(self):
        req = self.factory.post(reverse("orders:register"), {})
        csrf = CsrfViewMiddleware(lambda r: None)
        csrf_res = csrf.process_view(req, lambda r: None, (), {})
        self.assertIsNotNone(csrf_res)
        self.assertEqual(csrf_res.status_code, 403)
