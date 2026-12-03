import json
import secrets
import tempfile
from io import StringIO
from pathlib import Path

from django.contrib.auth.hashers import make_password
from django.core.cache import cache
from django.core.management import call_command
from django.test import TransactionTestCase, override_settings
from django.utils import timezone
from rest_framework.test import APIClient

from account.models import Account
from account.services.issue_tokens import issue_tokens
from catalog import messages, queries
from catalog.models import Bundle, Font
from catalog.options import BUNDLE_FILE, BUNDLE_PRICE

LOCMEM_CACHE = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}
CHECKOUT_URL = "https://buy.polar.sh/polar_cl_example"
FONT_SLUGS = ["kendi", "bituin", "alitaptap"]
FILE_KINDS = ["otf", "ttf", "woff2", "zip"]


class CatalogTests(TransactionTestCase):
    def setUp(self):
        cache.clear()
        self.folder = tempfile.TemporaryDirectory()
        self.private = Path(self.folder.name)
        self.settings_override = override_settings(CACHES=LOCMEM_CACHE, PRIVATE_DIR=self.private)
        self.settings_override.enable()
        self.manifest = self.make_manifest(FONT_SLUGS)
        for font in self.manifest["fonts"]:
            (self.private / "fonts" / font["slug"]).mkdir(parents=True)
            for name in font["files"].values():
                (self.private / "fonts" / font["slug"] / name).write_bytes(secrets.token_bytes(32))
        self.write_manifest(self.manifest)
        (self.private / "bundle").mkdir()
        (self.private / "bundle" / BUNDLE_FILE).write_bytes(secrets.token_bytes(64))
        call_command("import_fonts", stdout=StringIO())
        self.client = APIClient()
        self.owner = self.make_account("owner")

    def make_manifest(self, slugs):
        return {
            "fonts": [
                {
                    "slug": slug,
                    "family": slug.title(),
                    "description": f"The {slug} font.",
                    "category": "sans",
                    "glyph_count": 54,
                    "character_count": 87,
                    "files": {kind: f"{slug.title()}-Regular.{kind}" for kind in FILE_KINDS},
                }
                for slug in slugs
            ],
        }

    def write_manifest(self, manifest):
        (self.private / "fonts" / "manifest.json").write_text(json.dumps(manifest))

    def tearDown(self):
        self.settings_override.disable()
        self.folder.cleanup()

    def make_account(self, username):
        password_hash = make_password(secrets.token_urlsafe(16))
        account = Account.objects.create(
            username=username,
            email_address=f"{username}@example.com",
            password=password_hash,
            created_at=timezone.now(),
        )
        account.access = issue_tokens(account.account_id, password_hash)["access"]
        return account

    def post(self, path, body=None, account=None):
        headers = {"HTTP_AUTHORIZATION": f"Bearer {account.access}"} if account else {}
        return self.client.post(f"/api/{path}/", body or {}, format="json", **headers)

    def test_import_can_run_again_and_keeps_the_bundle(self):
        self.post("save-bundle", {"price_label": "$39", "checkout_url": CHECKOUT_URL}, self.owner)
        call_command("import_fonts", stdout=StringIO())
        self.assertEqual(list(Font.objects.order_by("position").values_list("slug", flat=True)), FONT_SLUGS)
        self.assertEqual(Bundle.objects.get().price_label, "$39")

    def test_import_removes_fonts_missing_from_the_manifest(self):
        self.write_manifest(self.make_manifest(["kendi"]))
        call_command("import_fonts", stdout=StringIO())
        self.assertEqual(list(Font.objects.values_list("slug", flat=True)), ["kendi"])

    def test_fonts_and_bundle_are_public_without_files(self):
        data = self.post("get-fonts").json()
        self.assertEqual([font["slug"] for font in data["fonts"]], FONT_SLUGS)
        self.assertEqual(set(data["fonts"][0]), {"slug", "family", "description", "category", "character_count"})
        self.assertEqual(data["bundle"], {"price_label": BUNDLE_PRICE, "checkout_url": "", "font_count": 3})

    def test_owner_endpoints_need_login(self):
        for path in ["dashboard", "save-bundle", "font-file", "bundle-file"]:
            self.assertEqual(self.post(path).status_code, 401)

    def test_dashboard_lists_files_and_sizes(self):
        data = self.post("dashboard", account=self.owner).json()
        self.assertEqual(data["fonts"][0]["files"]["zip"], {"name": "Kendi-Regular.zip", "size": 32})
        self.assertEqual(data["bundle"]["file"], {"name": BUNDLE_FILE, "size": 64})
        self.assertEqual(data["bundle"]["price_label"], BUNDLE_PRICE)

    def test_font_files_download(self):
        response = self.post("font-file", {"slug": "bituin", "kind": "woff2"}, self.owner)
        self.assertEqual(response["Content-Type"], "font/woff2")
        self.assertIn("Bituin-Regular.woff2", response["Content-Disposition"])
        self.assertEqual(len(b"".join(response.streaming_content)), 32)
        response = self.post("font-file", {"slug": "bituin", "kind": "zip"}, self.owner)
        self.assertEqual(response["Content-Type"], "application/zip")

    def test_bundle_file_downloads_and_reports_when_missing(self):
        response = self.post("bundle-file", account=self.owner)
        self.assertEqual(response["Content-Type"], "application/zip")
        self.assertIn(BUNDLE_FILE, response["Content-Disposition"])
        self.assertEqual(len(b"".join(response.streaming_content)), 64)
        (self.private / "bundle" / BUNDLE_FILE).unlink()
        self.assertEqual(self.post("bundle-file", account=self.owner).json(), {"error": messages.BUNDLE_MISSING})

    def test_bad_file_requests_return_errors(self):
        self.assertEqual(
            self.post("font-file", {"slug": "bituin", "kind": "exe"}, self.owner).json(),
            {"error": messages.BAD_FONT_KIND},
        )
        self.assertTrue(self.post("font-file", {"slug": "../x", "kind": "otf"}, self.owner).json()["not_found"])
        (self.private / "fonts" / "kendi" / "Kendi-Regular.ttf").unlink()
        self.assertEqual(
            self.post("font-file", {"slug": "kendi", "kind": "ttf"}, self.owner).json(),
            {"error": messages.FILE_MISSING},
        )

    def test_manifest_file_names_cannot_leave_the_private_folder(self):
        for name in ["../secret.otf", "/etc/passwd", ".hidden", "a/b.otf"]:
            manifest = self.make_manifest(FONT_SLUGS)
            manifest["fonts"][0]["files"]["otf"] = name
            with self.subTest(name=name):
                self.assertEqual(queries.import_fonts(manifest), {"error": messages.BAD_MANIFEST})

    def test_manifest_categories_must_be_known(self):
        for category in [None, "", "comic", ["sans"]]:
            manifest = self.make_manifest(FONT_SLUGS)
            manifest["fonts"][0]["category"] = category
            with self.subTest(category=category):
                self.assertEqual(queries.import_fonts(manifest), {"error": messages.BAD_MANIFEST})

    def test_save_bundle_checks_the_price_and_link(self):
        body = {"price_label": "$20", "checkout_url": CHECKOUT_URL}
        saved = self.post("save-bundle", body, self.owner).json()["bundle"]
        self.assertEqual((saved["price_label"], saved["checkout_url"]), ("$20", CHECKOUT_URL))
        self.assertEqual(self.post("get-fonts").json()["bundle"]["checkout_url"], CHECKOUT_URL)

        for changes in [{"checkout_url": "http://polar.sh/x"}, {"checkout_url": "javascript:alert(1)"}, {"price_label": ""}]:
            with self.subTest(changes=changes):
                self.assertIn("error", self.post("save-bundle", {**body, **changes}, self.owner).json())
        cleared = self.post("save-bundle", {**body, "checkout_url": ""}, self.owner).json()["bundle"]
        self.assertEqual(cleared["checkout_url"], "")
        self.assertEqual(Bundle.objects.count(), 1)
