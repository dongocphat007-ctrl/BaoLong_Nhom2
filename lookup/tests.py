"""Automated tests for lookup app (TV3 - Nguyễn Phan Minh Hiếu)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin


class LookupTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_certificate_lookup_vehicle_and_person(self):
        ok_vehicle = self.rf_get(
            reverse("lookup:certificate"),
            {"cert_type": "vehicle", "cert_number": "BL-XC-2026-001", "license_plate": "51H-12345"},
        )
        self.assertIn("Nguyễn Văn An", ok_vehicle.content.decode("utf-8"))

        empty = self.rf_get(
            reverse("lookup:certificate"),
            {"cert_type": "vehicle", "cert_number": ""},
        )
        self.assertIn("Vui lòng nhập Số GCNBH bắt buộc", empty.content.decode("utf-8"))

        sqli = self.rf_get(
            reverse("lookup:certificate"),
            {"cert_type": "person", "cert_number": "' OR '1'='1"},
        )
        self.assertIn("Không tìm thấy giấy chứng nhận", sqli.content.decode("utf-8"))

    def test_payment_and_claim_status_lookup(self):
        pay_ok = self.rf_get(
            reverse("lookup:payment"),
            {"contract_number": "HD-2026-001", "lookup_code": "PAY-2026-001"},
        )
        self.assertIn("5,500,000", pay_ok.content.decode("utf-8"))

        claim_ok = self.rf_get(
            reverse("lookup:claim_status"),
            {"claim_code": "BT-20261202-0001", "phone": "0901234567"},
        )
        self.assertIn("Nguyễn Văn Mẫu", claim_ok.content.decode("utf-8"))

        # Formatted or +84 phone variations also resolve cleanly
        claim_intl = self.rf_get(
            reverse("lookup:claim_status"),
            {"claim_code": "BT-20261202-0001", "phone": "+84 901 234 567"},
        )
        self.assertIn("Nguyễn Văn Mẫu", claim_intl.content.decode("utf-8"))
