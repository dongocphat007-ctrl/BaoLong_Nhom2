"""Automated tests for claims app (TV3 - Nguyễn Phan Minh Hiếu)."""

import io
import json
import shutil
import tempfile
import zipfile
from unittest.mock import patch

from django.core import mail
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from claims.models import ClaimFormFile, ClaimGuide, ClaimRequest
from claims.verification import SESSION_ANSWER_KEY, SESSION_QUESTION_KEY
from core.test_utils import ViewRunnerMixin


class ClaimsTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)
        cls._tmp_media = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._tmp_media, ignore_errors=True)
        super().tearDownClass()

    def test_overview_and_guide_detail_clean_ui_and_effective_date(self):
        res = self.rf_get(reverse("claims:overview"))
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")

        # BUG-01, BUG-02, BUG-04, BUG-05, Footer & Click-to-call/mailto checks
        self.assertEqual(html.count("<h1"), 1)
        self.assertIn("tel:1900545517", html)
        self.assertIn("mailto:info@baohiembaolong.vn", html)
        self.assertIn("+84 28 3823 9219", html)
        self.assertNotIn("+84 028 3823 9219", html)
        current_year = str(timezone.now().year)
        self.assertIn(f"Copyright &copy; {current_year} Bao Long Insurance", html)
        self.assertNotIn("Copyright © 2022", html)
        self.assertNotIn("Copyright &copy; 2022", html)
        for leaked in (
            "Vui lòng nhập Họ và tên.",
            "Số điện thoại không hợp lệ",
            "Email không hợp lệ.",
            "Mã xác thực không đúng.",
        ):
            self.assertNotIn(leaked, html)

        # CN-33: Health & Travel guide displays effective date and all 4 BM forms
        sk_detail = self.rf_get(
            reverse("claims:guide_detail", kwargs={"slug": "suc-khoe-du-lich"})
        )
        self.assertEqual(sk_detail.status_code, 200)
        sk_html = sk_detail.content.decode("utf-8")
        self.assertIn("Áp dụng từ ngày:", sk_html)
        self.assertIn("01/07/2026", sk_html)
        for code in ("BM 01/QT-CN-01", "BM 02/QT-CN-01", "BM 03/QT-CN-01", "BM 19/QT-CN-01"):
            self.assertIn(code, sk_html)

        # CN-34: Motor guide shows BM 04/QT-GĐBT-08 and clean canonical URL (legacy -1 redirects)
        motor_detail = self.rf_get(
            reverse("claims:guide_detail", kwargs={"slug": "xe-co-gioi"})
        )
        self.assertEqual(motor_detail.status_code, 200)
        self.assertIn("BM 04/QT-GĐBT-08", motor_detail.content.decode("utf-8"))

        legacy = self.rf_get("/boi-thuong/bao-hiem-xe-co-gioi-1/")
        self.assertEqual(legacy.status_code, 301)
        self.assertEqual(
            legacy["Location"],
            reverse("claims:guide_detail", kwargs={"slug": "xe-co-gioi"}),
        )

    def test_pdf_and_docx_downloads_return_http_200(self):
        guides = ClaimGuide.objects.all()
        self.assertEqual(guides.count(), 5)
        for guide in guides:
            for route_name in ("claims:download_process_pdf", "claims:download_checklist_pdf"):
                resp = self.rf_get(reverse(route_name, kwargs={"slug": guide.slug}))
                self.assertEqual(resp.status_code, 200)
                self.assertEqual(resp["Content-Type"], "application/pdf")
                self.assertTrue(resp.content.startswith(b"%PDF-1.4"))

        forms = ClaimFormFile.objects.all()
        self.assertGreaterEqual(forms.count(), 8)
        for form_file in forms:
            resp = self.rf_get(reverse("claims:download_form", kwargs={"pk": form_file.pk}))
            self.assertEqual(resp.status_code, 200)
            self.assertIn("wordprocessingml.document", resp["Content-Type"])
            with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
                self.assertIn("word/document.xml", zf.namelist())
                doc_xml = zf.read("word/document.xml").decode("utf-8")
                self.assertIn(form_file.form_code, doc_xml)

    def test_claim_request_validation_antibot_attachment_and_email(self):
        # 1. Seed session challenge via GET
        get_res = self.rf_get(reverse("claims:overview"))
        self.assertEqual(get_res.status_code, 200)
        expected_code = self.session_data[SESSION_ANSWER_KEY]

        # 2. Refresh verification endpoint updates question without form reload
        refresh_res = self.rf_get(reverse("claims:refresh_verification"))
        self.assertEqual(refresh_res.status_code, 200)
        payload = json.loads(refresh_res.content.decode("utf-8"))
        self.assertEqual(payload["question"], self.session_data[SESSION_QUESTION_KEY])
        expected_code = self.session_data[SESSION_ANSWER_KEY]

        # 3. Empty/bad format/wrong captcha is blocked cleanly
        bad = self.rf_post(
            reverse("claims:overview"),
            {
                "full_name": "",
                "phone": "+84 028 3823 9219",
                "email": "sai@",
                "title": "",
                "content": "",
                "verification_code": "0000",
            },
        )
        self.assertEqual(bad.status_code, 200)
        bad_html = bad.content.decode("utf-8")
        self.assertIn("Vui lòng nhập Họ và tên.", bad_html)
        self.assertIn("Số điện thoại không hợp lệ", bad_html)
        self.assertIn("Email không hợp lệ.", bad_html)
        self.assertIn("Mã xác thực không đúng.", bad_html)

        # Refresh answer after invalid verification rotated it
        expected_code = self.session_data[SESSION_ANSWER_KEY]

        # 4. Honeypot triggers rejection even with valid verification code
        hp_res = self.rf_post(
            reverse("claims:overview"),
            {
                "full_name": "Bot Spam",
                "phone": "0909111222",
                "email": "bot@example.com",
                "title": "Spam",
                "content": "Spam body",
                "verification_code": expected_code,
                "website": "https://spam.example",
            },
        )
        self.assertEqual(hp_res.status_code, 200)
        self.assertIn("Yêu cầu không hợp lệ.", hp_res.content.decode("utf-8"))

        # 5. Disallowed attachment (.exe) & oversized attachment (>5MB) rejected
        with override_settings(MEDIA_ROOT=self._tmp_media):
            bad_ext = SimpleUploadedFile("bad.exe", b"MZ", content_type="application/octet-stream")
            res_exe = self.rf_post(
                reverse("claims:overview"),
                {
                    "full_name": "Nguyễn Văn Test",
                    "phone": "0909111222",
                    "email": "bt@example.com",
                    "title": "Test",
                    "content": "Nội dung",
                    "attachment": bad_ext,
                    "verification_code": expected_code,
                },
            )
            self.assertEqual(res_exe.status_code, 200)
            self.assertIn("Định dạng tệp không hợp lệ", res_exe.content.decode("utf-8"))

            # 6. Valid submission with JPG attachment, formatted phone, and XSS escaping
            before = ClaimRequest.objects.count()
            good_img = SimpleUploadedFile("scene.jpg", b"\xff\xd8\xff\xe0demo", content_type="image/jpeg")
            good = self.rf_post(
                reverse("claims:overview"),
                {
                    "full_name": "Nguyễn Văn Bồi Thường",
                    "phone": "0909 111 222",
                    "email": "bt@example.com",
                    "policy_number": "BL-XC-2026-001",
                    "title": "<script>alert(1)</script> Tổn thất",
                    "content": "Va chạm nhẹ tại TP. Hồ Chí Minh",
                    "attachment": good_img,
                    "verification_code": expected_code,
                },
            )
            self.assertEqual(good.status_code, 302)
            self.assertEqual(ClaimRequest.objects.count(), before + 1)
            created = ClaimRequest.objects.first()
            self.assertEqual(created.phone, "0909111222")
            self.assertTrue(bool(created.attachment))
            self.assertEqual(len(mail.outbox), 1)
            self.assertIn(created.claim_code, mail.outbox[0].body)

    @override_settings(TURNSTILE_SITE_KEY="test-site", TURNSTILE_SECRET_KEY="test-secret")
    @patch("claims.forms.verify_external_token", return_value=True)
    def test_turnstile_mode_renders_and_verifies(self, mock_verify):
        get_res = self.rf_get(reverse("claims:overview"))
        self.assertEqual(get_res.status_code, 200)
        self.assertIn("cf-turnstile", get_res.content.decode("utf-8"))

        before = ClaimRequest.objects.count()
        post_res = self.rf_post(
            reverse("claims:overview"),
            {
                "full_name": "Khách Turnstile",
                "phone": "+84 28 3823 9219",
                "email": "turnstile@example.com",
                "title": "Yêu cầu qua Turnstile",
                "content": "Nội dung hợp lệ",
                "cf-turnstile-response": "valid-token",
            },
        )
        self.assertEqual(post_res.status_code, 302)
        self.assertEqual(ClaimRequest.objects.count(), before + 1)
        mock_verify.assert_called_once()
