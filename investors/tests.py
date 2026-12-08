"""Automated tests for investors app (TV4 - Huỳnh Thị Kim Trang)."""

import json
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin
from investors.models import InvestorDocument


class InvestorsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_investor_sections_year_filter_ajax_and_pdf(self):
        res_all = self.rf_get(reverse("investors:list"))
        self.assertEqual(res_all.status_code, 200)
        html_all = res_all.content.decode("utf-8")
        self.assertIn("BÁO CÁO TÀI CHÍNH", html_all)
        self.assertIn("ĐIỀU LỆ", html_all)
        self.assertIn("2015", html_all)
        self.assertIn("bctn2025.baolonginsurance.com.vn", html_all)
        self.assertNotIn("file-examples.com", html_all)
        self.assertNotIn("africau.edu", html_all)

        res_2025 = self.rf_get(reverse("investors:list"), {"year": "2025"})
        html_2025 = res_2025.content.decode("utf-8")
        self.assertIn("Báo cáo tài chính kiểm toán năm 2025", html_2025)
        self.assertNotIn("Báo cáo tài chính Quý I/2026", html_2025)

        # AJAX per-section filter endpoint
        ajax_res = self.rf_get(reverse("investors:filter_api"), {"category": "bctc", "year": "2025"})
        self.assertEqual(ajax_res.status_code, 200)
        payload = json.loads(ajax_res.content.decode("utf-8"))
        self.assertEqual(len(payload["documents"]), 1)
        self.assertIn("2025", payload["documents"][0]["title"])

        # Valid HTTP 200 PDF download
        charter = InvestorDocument.objects.filter(category="dieu-le").first()
        pdf_res = self.rf_get(reverse("investors:download_pdf", args=[charter.pk]))
        self.assertEqual(pdf_res.status_code, 200)
        self.assertEqual(pdf_res["Content-Type"], "application/pdf")
        self.assertTrue(pdf_res.content.startswith(b"%PDF-1.4"))
