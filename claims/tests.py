"""Automated tests for claims app (TV3 - Nguyễn Phan Minh Hiếu)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from claims.models import ClaimRequest
from core.test_utils import ViewRunnerMixin


class ClaimsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_overview_and_guide_detail(self):
        res = self.rf_get(reverse("claims:overview"))
        self.assertEqual(res.status_code, 200)
        detail = self.rf_get(
            reverse("claims:guide_detail", kwargs={"slug": "xe-co-gioi"})
        )
        self.assertEqual(detail.status_code, 200)

    def test_claim_request_validation_and_creation(self):
        bad = self.rf_post(
            reverse("claims:overview"),
            {
                "full_name": "A",
                "phone": "abc",
                "email": "a@example.com",
                "title": "Test",
                "content": "Nội dung",
            },
        )
        self.assertEqual(bad.status_code, 200)

        before = ClaimRequest.objects.count()
        good = self.rf_post(
            reverse("claims:overview"),
            {
                "full_name": "Nguyễn Văn Bồi Thường",
                "phone": "0909111222",
                "email": "bt@example.com",
                "policy_number": "BL-XC-2026-001",
                "title": "Thông báo tổn thất",
                "content": "Va chạm nhẹ tại TP.HCM",
            },
        )
        self.assertEqual(good.status_code, 302)
        self.assertEqual(ClaimRequest.objects.count(), before + 1)
