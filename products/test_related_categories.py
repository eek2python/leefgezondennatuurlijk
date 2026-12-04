from django.template.loader import render_to_string
from django.test import SimpleTestCase
from django.urls import reverse
from django.contrib.staticfiles import finders


class RelatedCategoriesTests(SimpleTestCase):
    def test_gourmetsets_card_is_available_from_other_categories(self):
        for category in ("hapjespannen", "wokpannen", "koekenpannen",
                         "airfryers", "vershoudcontainers", "snijplanken", None):
            with self.subTest(category=category):
                html = render_to_string(
                    "partials/related_categories.html", {"current_category": category}
                )
                self.assertIn(f'href="{reverse("gourmetsets")}"', html)
                self.assertIn("<span>Gourmetsets</span>", html)
                self.assertIn("images/thumbnails/gourmetsets.webp", html)
                self.assertNotIn("images/products/gourmetsets/", html)
        self.assertIsNotNone(finders.find(
            "images/thumbnails/gourmetsets.webp"
        ))

    def test_gourmetsets_does_not_link_to_itself(self):
        html = render_to_string(
            "partials/related_categories.html", {"current_category": "gourmetsets"}
        )
        self.assertNotIn(f'href="{reverse("gourmetsets")}"', html)
        self.assertIn(f'href="{reverse("airfryers")}"', html)
