"""Automated tests for network app (TV4 - Huỳnh Thị Kim Trang)."""

import json
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin
from network.models import Province


class NetworkTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_network_filter_and_wards_json_api(self):
        hanoi = Province.objects.get(name="Thành phố Hà Nội")
        res = self.rf_get(reverse("network:list"), {"province": hanoi.pk})
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")
        self.assertIn("Bảo Long Hà Nội", html)
        self.assertNotIn("Bảo Long Cần Thơ", html)

        api_res = self.rf_get(reverse("network:wards_api"), {"province": hanoi.pk})
        self.assertEqual(api_res.status_code, 200)
        wards = json.loads(api_res.content.decode("utf-8"))["wards"]
        self.assertTrue(any(w["name"] == "Phường Cửa Nam" for w in wards))
