"""Automated tests for core app (TV1 - Đỗ Ngọc Phát)."""

from datetime import date
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from core.models import SeasonalTheme, SiteSetting
from core.test_utils import ViewRunnerMixin
from core.theme import (
    matches_season_date,
    resolve_active_theme,
    resolve_parade_sequence,
    resolve_zodiac_for_year,
)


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
            "bl-seasonal-canvas",
            "bl-floating-nav",
            "+84 28 3823 9219",
            "mailto:info@baohiembaolong.vn",
            "tel:1900545517",
            "VỮNG NIỀM TIN",
        ]:
            self.assertIn(label, html)
        self.assertNotIn("+84 028 3823 9219", html)
        self.assertNotIn("Copyright &copy; 2022", html)
        self.assertIn(f"Copyright &copy; {date.today().year} Bao Long Insurance", html)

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


class SeasonalThemeOrchestrationTests(ViewRunnerMixin, TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)
        cls.admin_user = get_user_model().objects.create_superuser(
            "testadmin", "admin@test.local", "Pass@12345"
        )

    def test_year_wrap_and_in_year_date_schedules(self):
        winter = SeasonalTheme.objects.get(code="winter_fest")
        spring = SeasonalTheme.objects.get(code="spring_tet")
        self.assertTrue(matches_season_date(winter, date(2026, 12, 6)))
        self.assertTrue(matches_season_date(winter, date(2027, 1, 10)))
        self.assertFalse(matches_season_date(winter, date(2026, 3, 15)))
        self.assertTrue(matches_season_date(spring, date(2026, 2, 1)))
        self.assertFalse(matches_season_date(spring, date(2026, 7, 15)))

    def test_auto_seasonal_resolution_and_overrides(self):
        setting = SiteSetting.objects.first()
        setting.theme_mode = "auto"
        setting.save()

        # December 6 resolves to Winter snowflakes automatically
        theme_dec, is_prev = resolve_active_theme(None, setting, today=date(2026, 12, 6))
        self.assertFalse(is_prev)
        self.assertEqual(theme_dec.code, "winter_fest")
        self.assertEqual(theme_dec.particle_effect, "snowflakes")

        # July 15 resolves to Summer sunbeams automatically
        theme_jul, _ = resolve_active_theme(None, setting, today=date(2026, 7, 15))
        self.assertEqual(theme_jul.code, "summer_sun")

        # Force active from Admin overrides calendar schedule
        spring = SeasonalTheme.objects.get(code="spring_tet")
        spring.force_active = True
        spring.save()
        theme_forced, _ = resolve_active_theme(None, setting, today=date(2026, 12, 6))
        self.assertEqual(theme_forced.code, "spring_tet")
        spring.force_active = False
        spring.save()

        # Manual lock via SiteSetting picks selected manual_theme
        autumn = SeasonalTheme.objects.get(code="autumn_mid")
        setting.theme_mode = "manual"
        setting.manual_theme = autumn
        setting.save()
        theme_manual, _ = resolve_active_theme(None, setting, today=date(2026, 12, 6))
        self.assertEqual(theme_manual.code, "autumn_mid")

        # Standard mode uses BCTN 2025 constellation look
        setting.theme_mode = "standard"
        setting.save()
        theme_std, _ = resolve_active_theme(None, setting, today=date(2026, 12, 6))
        self.assertEqual(theme_std.code, "default")
        self.assertEqual(theme_std.particle_effect, "constellation")

    def test_preview_query_and_django_admin_orchestration(self):
        # Frontend URL theme query is completely disabled for BOTH anonymous visitors AND logged-in admin
        for actor in (None, self.admin_user):
            if actor:
                self.client.force_login(actor)
            else:
                self.client.logout()
            url_attempt = self.client.get(reverse("core:home"), {"preview_theme": "summer_sun"})
            self.assertEqual(url_attempt.status_code, 200)
            html = url_attempt.content.decode("utf-8")
            self.assertIn('data-effect="snowflakes"', html)
            self.assertNotIn('data-effect="sunbeams"', html)
            self.assertNotIn('id="bl-season-dock"', html)

        fav_res = self.rf_get(reverse("core:favicon"))
        self.assertEqual(fav_res.status_code, 200)
        self.assertIn("image/svg+xml", fav_res["Content-Type"])

        # Only Django Admin can switch active seasonal themes & effects
        self.client.force_login(self.admin_user)
        for code, expected_effect in [
            ("spring_tet", "petals"),
            ("summer_sun", "sunbeams"),
            ("autumn_mid", "leaves"),
            ("newyear_fireworks", "fireworks"),
            ("default", "constellation"),
        ]:
            theme_obj = SeasonalTheme.objects.get(code=code)
            self.client.post(reverse("admin:core_seasonaltheme_activate", args=[theme_obj.pk]))
            p_res = self.client.get(reverse("core:home"))
            self.assertEqual(p_res.status_code, 200)
            p_html = p_res.content.decode("utf-8")
            self.assertIn(f'data-effect="{expected_effect}"', p_html)
            self.assertIn('data-line-draw="1"', p_html)
            self.assertIn('data-shimmer="1"', p_html)
            self.assertIn("bl-side-decor", p_html)

        # Toggle 3 new switches off on default theme (currently active) and confirm DOM updates cleanly
        default_theme = SeasonalTheme.objects.get(code="default")
        default_theme.enable_scroll_line_draw = False
        default_theme.enable_gold_shimmer = False
        default_theme.enable_seasonal_side_decor = False
        default_theme.save()
        off_res = self.client.get(reverse("core:home"))
        off_html = off_res.content.decode("utf-8")
        self.assertIn('data-line-draw="0"', off_html)
        self.assertIn('data-shimmer="0"', off_html)
        self.assertIn('data-side-decor="0"', off_html)
        self.assertNotIn('id="bl-side-decor"', off_html)

        self.client.post(reverse("admin:core_seasonaltheme_restore_auto"))
        reset_html = self.client.get(reverse("core:home")).content.decode("utf-8")
        self.assertIn('data-effect="snowflakes"', reset_html)
        self.assertIn('data-speed="0.95"', reset_html)
        self.assertNotIn('data-speed="0,95"', reset_html)
        self.client.logout()

        # Verify inner-page BCTN enhancements render cleanly
        about_html = self.rf_get(reverse("cms:about")).content.decode("utf-8")
        self.assertIn("bl-timeline", about_html)
        self.assertIn("bl-floating-nav", about_html)
        inv_html = self.rf_get(reverse("investors:list")).content.decode("utf-8")
        self.assertIn("bl-bar-grid", inv_html)
        prod_html = self.rf_get(
            reverse("products:detail", kwargs={"slug": "bao-hiem-suc-khoe-toan-dien"})
        ).content.decode("utf-8")
        self.assertIn("bl-floating-nav", prod_html)

    def test_2026_zodiac_mascot_and_winter_santa_parade(self):
        self.assertEqual(resolve_zodiac_for_year(2026)[0], "horse")
        self.assertEqual(resolve_zodiac_for_year(2025)[0], "snake")
        self.assertEqual(resolve_zodiac_for_year(2024)[0], "dragon")
        self.assertEqual(resolve_zodiac_for_year(2027)[0], "goat")

        setting = SiteSetting.objects.first()
        setting.theme_mode = "auto"
        setting.zodiac_year = 2026
        setting.zodiac_mascot = "auto"
        setting.enable_zodiac_parade = True
        setting.save()

        winter = SeasonalTheme.objects.get(code="winter_fest")
        parade_winter = resolve_parade_sequence(None, setting, winter)
        self.assertTrue(parade_winter["enabled"])
        self.assertEqual(parade_winter["act1_code"], "horse")
        self.assertEqual(parade_winter["act2_code"], "santa")
        self.assertEqual(parade_winter["repeat_seconds"], 0)

        # Verify homepage HTML carries Act 1 (horse 2026) -> Act 2 (santa in winter) & canvas
        home_html = self.rf_get(reverse("core:home")).content.decode("utf-8")
        self.assertIn('data-parade="1"', home_html)
        self.assertIn('data-parade-act1="horse"', home_html)
        self.assertIn('data-parade-act2="santa"', home_html)
        self.assertIn('id="bl-parade-canvas"', home_html)
        self.assertIn("parade_effects.js", home_html)

        # Admin switch disables parade cleanly
        setting.enable_zodiac_parade = False
        setting.save()
        off_html = self.rf_get(reverse("core:home")).content.decode("utf-8")
        self.assertIn('data-parade="0"', off_html)

        # Neither regular users nor admin URL query params can switch zodiac or season on frontend
        setting.enable_zodiac_parade = True
        setting.save()
        regular_user = get_user_model().objects.create_user(
            username="regular_buyer", email="buyer@example.com", password="Pass@User123"
        )
        for actor in (None, regular_user, self.admin_user):
            if actor:
                self.client.force_login(actor)
            else:
                self.client.logout()
            blocked_html = self.client.get(
                reverse("core:home"), {"preview_theme": "spring_tet", "preview_zodiac": "snake"}
            ).content.decode("utf-8")
            self.assertIn('data-parade-act1="horse"', blocked_html)
            self.assertNotIn('data-parade-act1="snake"', blocked_html)
            self.assertNotIn('data-parade-act2="lion_dance"', blocked_html)
            self.assertNotIn('id="bl-season-dock"', blocked_html)

        # Themes, mascots & 3D artworks change strictly through Django Admin control
        self.client.force_login(self.admin_user)
        for code, expected_mascot, expected_art in [
            ("spring_tet", "lion_dance", "img/seasons/spring.jpg"),
            ("summer_sun", "summer_balloon", "img/seasons/summer.jpg"),
            ("autumn_mid", "lantern_carp", "img/seasons/autumn.jpg"),
            ("newyear_fireworks", "newyear_gala", "img/seasons/newyear.jpg"),
            ("default", "constellation_star", "img/seasons/standard.jpg"),
        ]:
            th = SeasonalTheme.objects.get(code=code)
            self.client.post(reverse("admin:core_seasonaltheme_activate", args=[th.pk]))
            html = self.client.get(reverse("core:home")).content.decode("utf-8")
            self.assertIn(f'data-parade-act2="{expected_mascot}"', html)
            self.assertIn(expected_art, html)

        self.client.post(reverse("admin:core_seasonaltheme_restore_auto"))

        admin_url = reverse("admin:core_seasonaltheme_changelist")
        admin_res = self.client.get(admin_url)
        self.assertEqual(admin_res.status_code, 200)
        admin_html = admin_res.content.decode("utf-8")
        self.assertIn("model-seasonaltheme", admin_html)
        self.assertIn("activate_forced_theme", admin_html)
        self.assertIn("ĐANG PHÁT", admin_html)

        sitesetting_res = self.client.get(reverse("admin:core_sitesetting_changelist"))
        self.assertEqual(sitesetting_res.status_code, 200)

        summer = SeasonalTheme.objects.get(code="summer_sun")
        action_res = self.client.post(
            admin_url,
            {
                "action": "activate_forced_theme",
                "_selected_action": [str(summer.pk)],
            },
            follow=True,
        )
        self.assertEqual(action_res.status_code, 200)
        summer.refresh_from_db()
        self.assertTrue(summer.force_active)

        # Test direct 1-click Admin row activate & restore-auto endpoints for staff
        autumn = SeasonalTheme.objects.get(code="autumn_mid")
        one_click_res = self.client.post(
            reverse("admin:core_seasonaltheme_activate", args=[autumn.pk]), follow=True
        )
        self.assertEqual(one_click_res.status_code, 200)
        autumn.refresh_from_db()
        summer.refresh_from_db()
        self.assertTrue(autumn.force_active)
        self.assertFalse(summer.force_active)

        restore_one_click = self.client.post(
            reverse("admin:core_seasonaltheme_restore_auto"), follow=True
        )
        self.assertEqual(restore_one_click.status_code, 200)
        autumn.refresh_from_db()
        self.assertFalse(autumn.force_active)

        # Also test bulk restore_auto_schedule clears force_active back to calendar mode
        restore_res = self.client.post(
            admin_url,
            {
                "action": "restore_auto_schedule",
                "_selected_action": [str(summer.pk)],
            },
            follow=True,
        )
        self.assertEqual(restore_res.status_code, 200)
        summer.refresh_from_db()
        self.assertFalse(summer.force_active)


class BilingualAndSessionSecurityTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_baolong", skip_users=True)

    def test_sessions_expire_at_browser_close(self):
        from django.conf import settings

        self.assertTrue(settings.SESSION_EXPIRE_AT_BROWSER_CLOSE)

    def test_full_site_english_has_zero_untranslated_vietnamese(self):
        import html as html_lib
        import re
        from claims.models import ClaimGuide, ClaimRequest
        from cms.models import Article, NewsCategory
        from core.i18n import VI_DIACRITICS_RE
        from lookup.models import PaymentRecord, PolicyCertificate
        from products.models import Product, ProductCategory
        from recruitment.models import JobPosting

        res = self.client.post(
            reverse("core:set_language"), {"lang": "en", "next": "/"}
        )
        self.assertEqual(res.status_code, 302)

        urls = [
            reverse("core:home"),
            reverse("core:search"),
            reverse("core:search") + "?q=Bao+Long",
            reverse("core:sitemap"),
            reverse("cms:about"),
            reverse("cms:contact"),
            reverse("cms:policy"),
            reverse("cms:news_list"),
            reverse("products:personal_list"),
            reverse("products:enterprise_list"),
            reverse("products:online_list"),
            reverse("products:disclosure_list"),
            reverse("investors:list"),
            reverse("claims:overview"),
            reverse("recruitment:job_list"),
            reverse("recruitment:job_list_alias"),
            reverse("recruitment:agent_page"),
            reverse("recruitment:agent_page_alias"),
            reverse("network:list"),
            reverse("lookup:certificate"),
            reverse("lookup:certificate") + "?cert_type=person",
            reverse("lookup:certificate") + "?cert_type=vehicle&submit=1",
            reverse("lookup:payment"),
            reverse("lookup:payment") + "?contract_number=INVALID&lookup_code=X",
            reverse("lookup:claim_status"),
            reverse("lookup:claim_status") + "?claim_code=INVALID&phone=0900",
            reverse("orders:portal_home"),
            reverse("orders:register"),
            reverse("orders:login"),
        ]

        for cat in NewsCategory.objects.all():
            urls.append(reverse("cms:news_category", args=[cat.slug]))
        for article in Article.objects.all():
            urls.append(article.get_absolute_url())
        for cat in ProductCategory.objects.filter(group_type="doanh-nghiep"):
            urls.append(reverse("products:enterprise_category", args=[cat.slug]))
        for prod in Product.objects.all():
            urls.append(prod.get_absolute_url())
        for guide in ClaimGuide.objects.all():
            urls.append(guide.get_absolute_url())
        for job in JobPosting.objects.all():
            urls.append(job.get_absolute_url())

        first_cert = PolicyCertificate.objects.first()
        if first_cert:
            urls.append(
                f"{reverse('lookup:certificate')}?cert_type={first_cert.cert_type}&cert_number={first_cert.cert_number}&submit=1"
            )
        first_pay = PaymentRecord.objects.first()
        if first_pay:
            urls.append(
                f"{reverse('lookup:payment')}?contract_number={first_pay.contract_number}&lookup_code={first_pay.lookup_code}"
            )
        first_claim = ClaimRequest.objects.first()
        if first_claim:
            urls.append(
                f"{reverse('lookup:claim_status')}?claim_code={first_claim.claim_code}&phone={first_claim.phone}"
            )

        strip_blocks = re.compile(r"<(script|style)\b[^>]*>.*?</\1>", re.S | re.I)
        strip_tags = re.compile(r"<[^>]+>")
        leaks = []

        for url in urls:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200, f"Failed GET {url}")
            raw = resp.content.decode("utf-8")
            if url == reverse("core:home"):
                self.assertIn('<html lang="en">', raw)
            cleaned = strip_blocks.sub(" ", raw)
            cleaned = strip_tags.sub(" ", cleaned)
            cleaned = html_lib.unescape(cleaned)
            seen_snippets = set()
            for match in VI_DIACRITICS_RE.finditer(cleaned):
                start = max(0, match.start() - 35)
                end = min(len(cleaned), match.end() + 35)
                snippet = " ".join(cleaned[start:end].split())
                if snippet not in seen_snippets:
                    seen_snippets.add(snippet)
                    leaks.append(f"{url} -> {snippet!r}")

        self.assertEqual(leaks, [], "Found untranslated Vietnamese in EN mode:\n" + "\n".join(leaks))

        # Also check wards API JSON & investor AJAX API JSON translate cleanly in EN mode
        from network.models import Province

        hanoi = Province.objects.get(name="Thành phố Hà Nội")
        api_resp = self.client.get(reverse("network:wards_api"), {"province": hanoi.pk})
        self.assertEqual(api_resp.status_code, 200)
        api_text = api_resp.content.decode("utf-8")
        self.assertIsNone(VI_DIACRITICS_RE.search(api_text), f"Untranslated ward JSON: {api_text[:200]}")

        ir_api = self.client.get(reverse("investors:filter_api"), {"category": "bctc"})
        self.assertEqual(ir_api.status_code, 200)
        ir_text = ir_api.content.decode("utf-8")
        self.assertIsNone(VI_DIACRITICS_RE.search(ir_text), f"Untranslated IR JSON: {ir_text[:200]}")


