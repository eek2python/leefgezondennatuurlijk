"""Site-wide regression tests for the unified mobile-first comparison tables."""
import re

from django.test import TestCase


ALL_COMPARISON_PATHS = (
    "/koekenpannen/",
    "/rvs-koekenpannen/",
    "/koolstofstalen-koekenpannen/",
    "/gietijzeren-koekenpannen/",
    "/hapjespannen/",
    "/wokpannen/",
    "/snijplanken/",
    "/vershoudcontainers/",
    "/vershoudcontainers/?uitvoering=3-delig",
    "/vershoudcontainers/?uitvoering=5-delig",
    "/airfryers/",
    "/airfryers/xl/",
    "/airfryers/dual/",
    "/gourmetsets/",
    "/pannensets/koekenpannensets/",
    "/kookpannensets/",
    "/complete-pannensets/",
    "/bak-braadsets/",
)


class UnifiedComparisonTableTests(TestCase):
    def test_all_categories_use_unified_table_structure_and_compact_controls(self):
        for path in ALL_COMPARISON_PATHS:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200, path)
                html = response.content.decode()
                self.assertIn("data-unified-comparison-scroll", html, path)
                self.assertNotIn("table-wrapper", html, path)

                table_match = re.search(
                    r'<table\b[^>]*class="[^"]*unified-comparison-table[^"]*"[^>]*>(.*?)</table>',
                    html,
                    re.S,
                )
                self.assertIsNotNone(table_match, path)
                table = table_match.group(1)

                # Semantic structure: thead + tbody + th[scope="col"] + th[scope="row"].
                self.assertIn("<thead>", table)
                self.assertIn("<tbody>", table)
                self.assertIn('scope="col"', table)
                self.assertIn('scope="row"', table)

                # Fixed columns present with standardized headers.
                self.assertIn(">Product</th>", table)
                self.assertIn(">Prijsniveau</th>", table)
                self.assertIn(">Beoordeling</th>", table)
                self.assertIn(">Actie</th>", table)

                # No repeated "Onze beoordeling:" label inside any comparison table.
                self.assertNotIn("Onze beoordeling:", table)

                # Compact table CTA labels when commercial/official links exist.
                if "data-link-type=" in table:
                    self.assertRegex(table, r">Bekijk (?:prijs|product) →</a>")
                    self.assertRegex(table, r'aria-label="Bekijk (?:prijs|product) van ')

    def test_gourmetsets_preserves_all_category_specific_columns(self):
        response = self.client.get("/gourmetsets/")
        self.assertEqual(response.status_code, 200)
        table = re.search(
            r'<table\b[^>]*class="[^"]*unified-comparison-table[^"]*"[^>]*>(.*?)</table>',
            response.content.decode(),
            re.S,
        ).group(1)
        headers = [
            re.sub(r"\s+", " ", h).strip()
            for h in re.findall(r'<th\s+scope="col"[^>]*>(.*?)</th>', table, re.S)
        ]
        self.assertEqual(
            headers,
            [
                "Product", "Personen", "Pannetjes", "Type plaat", "Vermogen",
                "Temperatuurregeling", "PFAS-vrij: bakplaat", "PFAS-vrij: pannetjes",
                "Prijsniveau", "Beoordeling", "Actie",
            ],
        )

    def test_vershoudcontainers_preserves_total_column_for_sets_only(self):
        single = self.client.get("/vershoudcontainers/").content.decode()
        set3 = self.client.get("/vershoudcontainers/?uitvoering=3-delig").content.decode()
        self.assertNotIn(">Totale inhoud</th>", single)
        self.assertIn(">Totale inhoud</th>", set3)
        self.assertIn(">Inhoud</th>", single)
        self.assertIn(">Formaat</th>", single)
