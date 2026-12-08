"""Automated tests for products app (TV2 - Lâm Chí Vĩ)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin


class ProductsViewsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_category_and_disclosure_pages(self):
        for route in [
            reverse("products:personal_list"),
            reverse("products:enterprise_list"),
            reverse("products:online_list"),
            reverse("products:disclosure_list"),
        ]:
            res = self.rf_get(route)
            self.assertEqual(res.status_code, 200)

    def test_product_detail_and_bta_redirect(self):
        detail = self.rf_get(
            reverse("products:detail", kwargs={"slug": "bao-hiem-suc-khoe-toan-dien"})
        )
        self.assertEqual(detail.status_code, 200)
        self.assertIn("Chương trình chính", detail.content.decode("utf-8"))

        bta = self.rf_get(
            reverse("products:detail", kwargs={"slug": "bao-hiem-bao-tam-an"})
        )
        self.assertEqual(bta.status_code, 302)
        self.assertEqual(bta["Location"], reverse("orders:register"))
