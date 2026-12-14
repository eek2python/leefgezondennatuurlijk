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

    def test_structured_comparison_table_columns_and_values_per_format(self):
        from utils.airfryer_comparison import build_airfryer_comparison_rows

        expected_headers = {
            "compact": [
                "Product", "Inhoud", "Mand / schaal", "Crispplaat",
                "Temperatuur", "Programma’s", "Vaatwasser",
                "Prijsniveau", "Beoordeling", "Actie",
            ],
            "xl": [
                "Product", "Inhoud", "Mand / schaal", "Crispplaat",
                "Temperatuur", "Programma’s", "Vaatwasser",
                "Prijsniveau", "Beoordeling", "Actie",
            ],
            "dual": [
                "Product", "Inhoud", "Mand / schaal", "Crispplaat",
                "Temperatuur", "Programma’s", "Kookzone-indeling", "Zonefuncties",
                "Vaatwasser", "Prijsniveau", "Beoordeling", "Actie",
            ],
        }
        for fmt, path in self.FORMAT_PATHS.items():
            with self.subTest(fmt=fmt):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                html = response.content.decode()
                table = re.search(
                    r'<table\b[^>]*class="[^"]*airfryer-comparison-table[^"]*"[^>]*>(.*?)</table>',
                    html,
                    re.S,
                ).group(1)
                headers = [
                    re.sub(r"\s+", " ", h).strip()
                    for h in re.findall(r'<th\s+scope="col"[^>]*>(.*?)</th>', table, re.S)
                ]
                self.assertEqual(headers, expected_headers[fmt])
                self.assertNotIn("Kenmerken</th>", table)
                self.assertNotIn("Onze beoordeling:", table)
                self.assertIn(
                    "Bij alle geselecteerde modellen is de PFAS-vrije status van de relevante voedselcontactonderdelen voldoende onderbouwd.",
                    html,
                )
                rows = build_airfryer_comparison_rows(response.context["products"], fmt)
                for row in rows:
                    self.assertIn(str(escape(row["capacity"])), table)
                    self.assertIn(str(escape(row["container"])), table)
                    self.assertIn(str(escape(row["crisp_plate"])), table)
                    self.assertIn(str(escape(row["dishwasher_safe_parts"])), table)
                    self.assertIn(f'aria-label="Bekijk prijs van {escape(row["product"]["name"])}"', table)
                    self.assertIn(">Bekijk prijs →</a>", table)
                    # Concrete sale prices must never appear in the comparison table.
                    price = row["product"].get("price")
                    if price is not None:
                        self.assertNotIn(f"€{price}", table)
                # Product cards outside the table keep their full resolved CTA label.
                outside_table = html.replace(table, "")
                for row in rows:
                    link = row["product"].get("resolved_link")
                    if link and link.url:
                        self.assertIn(f">{escape(link.label)}</a>", outside_table)

    def test_missing_specs_and_dishwasher_none_vs_empty_list(self):
        from utils.airfryer_comparison import build_airfryer_comparison_rows
        from utils.variant_helpers import ProductLink

        sample = [
            {
                "name": "Test Airfryer A",
                "slug": "test-a",
                "display_price_range": "€€",
                "comparison": {
                    "capacity": "",
                    "container": None,
                    "crisp_plate": "Keramisch",
                    "temperature_range": "",
                    "program_count": None,
                    "zone_layout": None,
                    "zone_functions": "",
                    "dishwasher_safe_parts": None,
                },
                "resolved_link": ProductLink(
                    url="https://example.com/official",
                    link_type="official",
                    label="Bekijk op officiële website →",
                    rel="nofollow noopener",
                    is_commercial=False,
                ),
            },
            {
                "name": "Test Airfryer B",
                "slug": "test-b",
                "display_price_range": "",
                "comparison": {
                    "capacity": "5 L",
                    "container": "Glas",
                    "crisp_plate": "Keramisch",
                    "temperature_range": "60–200 °C",
                    "program_count": 0,
                    "zone_layout": "Twee manden",
                    "zone_functions": "Niet van toepassing",
                    "dishwasher_safe_parts": [],
                },
            },
        ]
        rows = build_airfryer_comparison_rows(sample, "dual")
        self.assertEqual(rows[0]["capacity"], "Niet vermeld")
        self.assertEqual(rows[0]["container"], "Niet vermeld")
        self.assertEqual(rows[0]["program_count"], "Niet vermeld")
        self.assertEqual(rows[0]["dishwasher_safe_parts"], "Niet vermeld")
        self.assertEqual(rows[0]["zone_layout"], "Niet vermeld")
        self.assertEqual(rows[1]["program_count"], "0")
        self.assertEqual(rows[1]["dishwasher_safe_parts"], "Niet vaatwasserbestendig")
        self.assertEqual(rows[1]["zone_functions"], "Niet van toepassing")
        self.assertEqual(rows[1]["price_range"], "Niet vermeld")

        from django.template.loader import render_to_string
        official_html = render_to_string("includes/product_link.html", {
            "resolved_link": sample[0]["resolved_link"],
            "link_product": sample[0],
            "link_small": True,
            "link_compact": True,
        })
        self.assertIn(">Bekijk product →</a>", official_html)
        self.assertIn('aria-label="Bekijk product van Test Airfryer A"', official_html)
        self.assertNotIn("sponsored", official_html)
