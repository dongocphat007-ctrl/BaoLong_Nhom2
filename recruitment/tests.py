"""Automated tests for recruitment app (TV4 - Huỳnh Thị Kim Trang)."""

import shutil
import tempfile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from core.test_utils import ViewRunnerMixin
from network.models import Province, Ward
from recruitment.models import AgentRegistration, JobApplication, JobPosting


class RecruitmentTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)
        cls._tmp_media = tempfile.mkdtemp()

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._tmp_media, ignore_errors=True)
        super().tearDownClass()

    def test_job_list_filter(self):
        self.assertEqual(JobPosting.objects.filter(is_active=True).count(), 5)
        res_all = self.rf_get(reverse("recruitment:job_list"))
        self.assertEqual(res_all.status_code, 200)
        html_all = res_all.content.decode("utf-8")
        self.assertIn("05", html_all)
        self.assertIn("hrNewsCarousel", html_all)
        self.assertIn("Chính sách nhân sự", html_all)

        # Official URL alias also resolves 200
        self.assertEqual(self.rf_get(reverse("recruitment:job_list_alias")).status_code, 200)

        res = self.rf_get(
            reverse("recruitment:job_list"), {"location": "Thành phố Hà Nội"}
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("Giám đốc Công ty Thành viên", res.content.decode("utf-8"))

    def test_cv_upload_validation_and_submission(self):
        job = JobPosting.objects.first()
        url = reverse("recruitment:job_detail", kwargs={"pk": job.pk})

        with override_settings(MEDIA_ROOT=self._tmp_media):
            bad_ext = SimpleUploadedFile("virus.exe", b"mz", content_type="application/octet-stream")
            res_ext = self.rf_post(
                url,
                {
                    "full_name": "Ứng Viên",
                    "phone": "0901234567",
                    "email": "uv@example.com",
                    "cv_file": bad_ext,
                    "agreed_privacy": "on",
                },
            )
            self.assertEqual(res_ext.status_code, 200)
            self.assertEqual(JobApplication.objects.count(), 0)

            too_big = SimpleUploadedFile("big.pdf", b"a" * (1024 * 1024 + 10), content_type="application/pdf")
            res_big = self.rf_post(
                url,
                {
                    "full_name": "Ứng Viên",
                    "phone": "0901234567",
                    "email": "uv@example.com",
                    "cv_file": too_big,
                    "agreed_privacy": "on",
                },
            )
            self.assertEqual(res_big.status_code, 200)
            self.assertEqual(JobApplication.objects.count(), 0)

            good_cv = SimpleUploadedFile("cv.pdf", b"%PDF-1.4 demo", content_type="application/pdf")
            res_ok = self.rf_post(
                url,
                {
                    "full_name": "Ứng Viên Hợp Lệ",
                    "phone": "0901234567",
                    "email": "uv@example.com",
                    "cv_file": good_cv,
                    "agreed_privacy": "on",
                },
            )
            self.assertEqual(res_ok.status_code, 302)
            self.assertEqual(JobApplication.objects.count(), 1)

    def test_agent_registration_cross_province_ward_validation(self):
        hcm = Province.objects.get(name="TP. Hồ Chí Minh")
        hanoi = Province.objects.get(name="Thành phố Hà Nội")
        hanoi_ward = Ward.objects.filter(province=hanoi).first()
        hcm_ward = Ward.objects.filter(province=hcm).first()

        bad_res = self.rf_post(
            reverse("recruitment:agent_page"),
            {
                "full_name": "Đại Lý Test",
                "phone": "0901234567",
                "email": "dl@example.com",
                "province": hcm.pk,
                "ward": hanoi_ward.pk,
                "id_number": "079095001122",
                "issue_date": "2022-05-10",
                "issue_place": "Cục CSQLHC",
                "gender": "Nam",
                "purpose": "Phát triển đại lý",
            },
        )
        self.assertEqual(bad_res.status_code, 200)
        self.assertEqual(AgentRegistration.objects.count(), 0)

        good_res = self.rf_post(
            reverse("recruitment:agent_page"),
            {
                "full_name": "Đại Lý Test",
                "phone": "0901234567",
                "email": "dl@example.com",
                "province": hcm.pk,
                "ward": hcm_ward.pk,
                "id_number": "079095001122",
                "issue_date": "2022-05-10",
                "issue_place": "Cục CSQLHC",
                "gender": "Nam",
                "purpose": "Phát triển đại lý",
            },
        )
        self.assertEqual(good_res.status_code, 302)
        self.assertEqual(AgentRegistration.objects.count(), 1)

    def test_agent_page_34_provinces_sticky_nav_and_negative_formats(self):
        res = self.rf_get(reverse("recruitment:agent_page"))
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")
        self.assertEqual(Province.objects.count(), 34)
        for anchor in ("#section-1", "#section-2", "#section-3", "#section-4", "#section-5"):
            self.assertIn(anchor, html)
        self.assertNotIn("agreed_terms", html)
        self.assertEqual(self.rf_get(reverse("recruitment:agent_page_alias")).status_code, 200)

        hcm = Province.objects.get(name="TP. Hồ Chí Minh")
        hcm_ward = Ward.objects.filter(province=hcm).first()
        bad_format_res = self.rf_post(
            reverse("recruitment:agent_page"),
            {
                "full_name": "Đại Lý Sai",
                "phone": "123",
                "email": "sai@",
                "province": hcm.pk,
                "ward": hcm_ward.pk,
                "id_number": "abc123",
                "issue_date": "2022-05-10",
                "issue_place": "Hà Nội",
                "gender": "Nam",
                "purpose": "Test validation",
            },
        )
        self.assertEqual(bad_format_res.status_code, 200)
        err_html = bad_format_res.content.decode("utf-8")
        self.assertIn("Số điện thoại không hợp lệ", err_html)
        self.assertIn("Số CMND/CCCD phải gồm 9 đến 12 chữ số", err_html)
        self.assertEqual(AgentRegistration.objects.count(), 0)
