"""Automated tests for network app (TV4 - Huỳnh Thị Kim Trang)."""

import json
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.test_utils import ViewRunnerMixin
from network.models import Branch, Province, Ward


class NetworkTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_network_filter_and_wards_json_api(self):
        # 25 Network provinces (34 total provinces including Agent Registration) and 46+ branches
        self.assertEqual(Province.objects.count(), 34)
        self.assertGreaterEqual(Branch.objects.count(), 46)

        res_all = self.rf_get(reverse("network:list"))
        self.assertEqual(res_all.status_code, 200)
        html_all = res_all.content.decode("utf-8")
        self.assertIn('id="bl-network-map"', html_all)

        hanoi = Province.objects.get(name="Thành phố Hà Nội")
        cua_nam = Ward.objects.get(province=hanoi, name="Phường Cửa Nam")
        ba_dinh = Ward.objects.get(province=hanoi, name="Phường Ba Đình")

        res = self.rf_get(reverse("network:list"), {"province": hanoi.pk, "ward": cua_nam.pk})
        self.assertEqual(res.status_code, 200)
        html = res.content.decode("utf-8")
        for b in [
            "Bảo Long Hà Nội",
            "Bảo Long Thủ Đô",
            "Bảo Long Thăng Long",
            "Sở Giao dịch Miền Bắc",
            "Bảo Long Đông Đô",
        ]:
            self.assertIn(b, html)
        self.assertNotIn("Bảo Long Cần Thơ", html)

        # Unpopulated ward yields clean empty-state without crash
        res_empty = self.rf_get(reverse("network:list"), {"province": hanoi.pk, "ward": ba_dinh.pk})
        self.assertEqual(res_empty.status_code, 200)
        self.assertIn("Không tìm thấy chi nhánh", res_empty.content.decode("utf-8"))

        api_res = self.rf_get(reverse("network:wards_api"), {"province": hanoi.pk})
        self.assertEqual(api_res.status_code, 200)
        wards = json.loads(api_res.content.decode("utf-8"))["wards"]
        self.assertTrue(any(w["name"] == "Phường Cửa Nam" for w in wards))
