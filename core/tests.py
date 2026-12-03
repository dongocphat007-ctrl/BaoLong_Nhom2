"""Automated tests for core app (TV1 - Đỗ Ngọc Phát)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin


class CoreViewsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_home_renders_and_contains_11_nav_links(self):
        response = self.rf_get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        html = response.content.decode("utf-8")
        for label in [
            "Trang chủ",
            "Giới thiệu",
            "Sản phẩm",
            "Nhà đầu tư",
            "Bồi thường",
            "Tuyển dụng - Đại lý",
            "Mạng lưới",
            "Tin tức - Sự kiện",
            "Liên hệ",
            "Cổng tra cứu",
            "Chính sách",
        ]:
            self.assertIn(label, html)

    def test_global_search_valid_empty_and_xss_escaped(self):
        res_valid = self.rf_get(reverse("core:search"), {"q": "ô tô"})
        self.assertEqual(res_valid.status_code, 200)
        self.assertIn("Bảo hiểm Xe ô tô", res_valid.content.decode("utf-8"))

        res_empty = self.rf_get(reverse("core:search"), {"q": "   "})
        self.assertEqual(res_empty.status_code, 200)

        res_xss = self.rf_get(
            reverse("core:search"), {"q": "<script>alert(1)</script>"}
        )
        self.assertEqual(res_xss.status_code, 200)
        self.assertNotIn("<script>alert(1)</script>", res_xss.content.decode("utf-8"))

    def test_language_switch_and_sitemap(self):
        res = self.rf_post(
            reverse("core:set_language"), {"lang": "en", "next": "/"}
        )
        self.assertEqual(res.status_code, 302)
        home_en = self.rf_get(reverse("core:home"))
        self.assertIn("FEATURED PRODUCTS", home_en.content.decode("utf-8"))

        sitemap = self.rf_get(reverse("core:sitemap"))
        self.assertEqual(sitemap.status_code, 200)
