"""Render the updated airfryer content and format groups without altering editorial data."""
import copy
import json
import re
from unittest.mock import patch

from django.test import TestCase
from django.utils.html import escape

from products.content_airfryers import CONTENT
from products.products_airfryers import PRODUCTS
from products.rankings_airfryers import RANKINGS
from utils.quick_picks import AWARD_ORDER, build_quick_picks


class AirfryerContentTests(TestCase):
    FORMAT_PATHS = {
        "compact": "/airfryers/",
        "xl": "/airfryers/xl/",
        "dual": "/airfryers/dual/",
    }

    def test_formats_render_supplied_content_and_preserve_source_data(self):
        before = copy.deepcopy((CONTENT, PRODUCTS, RANKINGS))

        def check_strings(value, html):
            if isinstance(value, dict):
                for key, child in value.items():
                    if key not in ("ranges_by_size", "formats"):
                        check_strings(child, html)
            elif isinstance(value, list):
                for child in value:
                    check_strings(child, html)
            elif isinstance(value, str):
                self.assertTrue(value in html or str(escape(value)) in html, value)

        for fmt, path in self.FORMAT_PATHS.items():
            keys = RANKINGS[fmt]
            with self.subTest(fmt=fmt):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                html, context = response.content.decode(), response.context
                self.assertEqual(html.count("<h1>"), 1)
                self.assertEqual(context["conclusie"], {})
                self.assertNotContains(response, "{selected_format}")
                self.assertNotContains(response, "{product_count}")
                self.assertNotContains(response, 'class="top-picks')
                self.assertNotRegex(html, r"<h[1-6][^>]*>\s*</h[1-6]>")
                self.assertNotRegex(html, r"\(&#x27;(?:title|intro|bullets|outro)&#x27;,")
                check_strings(context["content"], html)
                fmt_meta = context["content"]["formats"][fmt]
                self.assertIn(fmt_meta["h1"], html)
                self.assertIn(fmt_meta["intro_extra"], html)
                for label in (row["label"] for row in CONTENT["formats"].values()):
                    self.assertIn(str(escape(label)), html)

                positions = [
                    re.search(
                        r"<h2[^>]*>\s*"
                        + re.escape(str(escape(context["content"][key]["title"])))
                        + r"\s*</h2>",
                        html,
                    ).start()
                    for key in (
                        "price_guide",
                        "how_we_assess",
                        "size_guide",
                        "why_choose",
                        "tips",
                        "faq",
                    )
                ]
                self.assertEqual(positions, sorted(positions))
                self.assertLess(html.index("</table>"), positions[0])

                products = context["products"]
                self.assertEqual([p["slug"] for p in products], [PRODUCTS[k]["slug"] for k in keys])
                for product, key in zip(products, keys):
                    for field in (
                        "name",
                        "rating",
                        "award",
                        "price",
                        "reference_price",
                        "price_range",
                        "pros",
                        "cons",
                        "verdict",
                        "affiliate_url",
                        "retailer_url",
                        "comparison_features",
                    ):
                        self.assertEqual(product.get(field), PRODUCTS[key].get(field), (key, field))

                self.assertEqual(context["quick_picks"], build_quick_picks(products))
                for pick in context["quick_picks"]:
                    product = pick["product"]
                    self.assertTrue(any(product is p for p in products))
                    self.assertContains(response, f'href="#product-{product["slug"]}"', count=1)
                    self.assertContains(response, f'id="product-{product["slug"]}" tabindex="-1"', count=1)
                if not context["quick_picks"]:
                    self.assertNotContains(response, 'id="snel-kiezen"')

                self.assertEqual(json.loads(context["json_ld"])["numberOfItems"], len(products))
                self.assertEqual(
                    len(json.loads(context["faq_ld"])["mainEntity"]),
                    len(CONTENT["faq"]["items"]),
                )
        self.assertEqual((CONTENT, PRODUCTS, RANKINGS), before)

    def test_price_explanation_uses_only_selected_format(self):
        for fmt, path in self.FORMAT_PATHS.items():
            with self.subTest(fmt=fmt):
                response = self.client.get(path)
                expected = CONTENT["price_guide"]["ranges_by_size"][fmt]
                self.assertEqual(response.context["content"]["price_guide"]["ranges"], expected)
                section = re.search(
                    r'<details id="prijsniveaus".*?</details>',
                    response.content.decode(),
                    re.S,
                ).group()
                self.assertEqual(section.count("<li>"), 4)
                for level in expected:
                    self.assertIn(f'<strong>{level["label"]}</strong>: {level["description"]}', section)
                for levels in CONTENT["price_guide"]["ranges_by_size"].values():
                    for level in levels:
                        if level not in expected:
                            self.assertNotIn(level["description"], section)

    def test_compact_slug_redirects_and_unknown_format_returns_404(self):
        redirect_response = self.client.get("/airfryers/compact/")
        self.assertEqual(redirect_response.status_code, 301)
        self.assertEqual(redirect_response["Location"], "/airfryers/")
        self.assertEqual(self.client.get("/airfryers/onbekend/").status_code, 404)

    def test_missing_price_ranges_are_not_borrowed(self):
        content = copy.deepcopy(CONTENT)
        del content["price_guide"]["ranges_by_size"]["compact"]
        with patch("products.views.AIRFRYERS_CONTENT", content):
            response = self.client.get("/airfryers/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["content"]["price_guide"]["ranges"], [])

    def test_zero_to_three_awards_do_not_add_placeholder_picks(self):
        for count in range(4):
            products = copy.deepcopy(PRODUCTS)
            for index, key in enumerate(RANKINGS["compact"]):
                products[key]["award"] = list(AWARD_ORDER)[index] if index < count else ""
            with self.subTest(count=count), patch("products.views.AIRFRYERS_PRODUCTS", products):
                response = self.client.get("/airfryers/")
                self.assertContains(response, 'class="ceramic-quick-pick"', count=count)
                if not count:
                    self.assertNotContains(response, 'id="snel-kiezen"')
