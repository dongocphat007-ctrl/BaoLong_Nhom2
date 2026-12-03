"""Automated tests for investors app (TV4 - Huỳnh Thị Kim Trang)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin


class InvestorsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_investor_sections_and_year_filter(self):
        res_all = self.rf_get(reverse("investors:list"))
        self.assertEqual(res_all.status_code, 200)
        html_all = res_all.content.decode("utf-8")
        self.assertIn("BÁO CÁO TÀI CHÍNH", html_all)
        self.assertIn("ĐIỀU LỆ", html_all)

        res_2025 = self.rf_get(reverse("investors:list"), {"year": "2025"})
        html_2025 = res_2025.content.decode("utf-8")
        self.assertIn("Báo cáo tài chính kiểm toán năm 2025", html_2025)
        self.assertNotIn("Báo cáo tài chính Quý I/2026", html_2025)
