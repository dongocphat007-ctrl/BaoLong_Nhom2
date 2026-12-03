"""Automated tests for cms app (TV5 - Nguyễn Thị Yến Nhi)."""

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from cms.models import ContactMessage
from core.test_utils import ViewRunnerMixin


class CmsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_about_policy_and_news_pages(self):
        about = self.rf_get(reverse("cms:about"))
        self.assertEqual(about.status_code, 200)
        self.assertIn("HỘI ĐỒNG QUẢN TRỊ", about.content.decode("utf-8"))

        policy = self.rf_get(reverse("cms:policy"))
        self.assertEqual(policy.status_code, 200)
        self.assertIn("Chính sách bảo vệ và xử lý dữ liệu cá nhân", policy.content.decode("utf-8"))

        news = self.rf_get(reverse("cms:news_list"))
        self.assertEqual(news.status_code, 200)
        news_p2 = self.rf_get(reverse("cms:news_list"), {"page": 2})
        self.assertEqual(news_p2.status_code, 200)

        detail = self.rf_get(
            reverse(
                "cms:news_detail",
                kwargs={"slug": "bao-long-day-manh-chuyen-doi-so-2026"},
            )
        )
        self.assertEqual(detail.status_code, 200)
        self.assertIn("Tin liên quan", detail.content.decode("utf-8"))

    def test_contact_form_validation_and_submission(self):
        bad = self.rf_post(
            reverse("cms:contact"),
            {"full_name": "A", "phone": "abc", "email": "sai", "content": "Hi"},
        )
        self.assertEqual(bad.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)

        good = self.rf_post(
            reverse("cms:contact"),
            {
                "full_name": "Trần Văn Bình",
                "phone": "0909888777",
                "email": "binh@example.com",
                "content": "Liên hệ tư vấn dịch vụ",
            },
        )
        self.assertEqual(good.status_code, 302)
        self.assertEqual(ContactMessage.objects.count(), 1)
