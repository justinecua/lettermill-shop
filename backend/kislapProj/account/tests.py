import secrets
from io import StringIO
from unittest.mock import patch

from django.contrib.auth.hashers import make_password
from django.core.cache import cache
from django.core.management import CommandError, call_command
from django.test import TransactionTestCase, override_settings
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from account import messages, queries
from account.models import Account

TEST_PASSWORD = secrets.token_urlsafe(16)
WRONG_PASSWORD = secrets.token_urlsafe(16)
LOCMEM_CACHE = {"default": {"BACKEND": "django.core.cache.backends.locmem.LocMemCache"}}


@override_settings(CACHES=LOCMEM_CACHE, CLIENT_IP_HEADER="REMOTE_ADDR")
class AccountTests(TransactionTestCase):
    def setUp(self):
        cache.clear()
        self.client = APIClient()

    def post(self, path, body=None, **headers):
        return self.client.post(f"/api/{path}/", body or {}, format="json", **headers)

    def create(self, **changes):
        body = {"username": "Ana", "email_address": "Ana@Example.com", "password": TEST_PASSWORD}
        return queries.create_owner({**body, **changes})

    def login(self, name="ana"):
        return self.post("login", {"username": name, "password": TEST_PASSWORD}).json()

    def my_account(self, access):
        return self.post("my-account", HTTP_AUTHORIZATION=f"Bearer {access}")

    def test_create_owner_hashes_the_password(self):
        user = self.create()["user"]
        account = Account.objects.get()
        self.assertEqual(user, {
            "account_id": account.account_id,
            "username": "Ana",
            "email_address": "ana@example.com",
        })
        self.assertNotEqual(account.password, TEST_PASSWORD)
        self.assertEqual(self.my_account(self.login()["access"]).json(), {"user": user})

    def test_create_owner_rejects_bad_input(self):
        cases = [
            {"username": "ab"},
            {"username": "ana@example.com"},
            {"email_address": "not-an-email"},
            {"password": TEST_PASSWORD[:7]},
            {"password": "".join(secrets.choice("0123456789") for _ in range(12))},
        ]
        for changes in cases:
            with self.subTest(fields=list(changes)):
                self.assertIn("error", self.create(**changes))
        self.assertFalse(Account.objects.exists())

    def test_duplicates_ignore_letter_case(self):
        self.create()
        self.assertEqual(self.create(username="ANA", email_address="b@example.com")["error"], messages.USERNAME_TAKEN)
        self.assertEqual(self.create(username="ben", email_address="ANA@example.com")["error"], messages.EMAIL_TAKEN)

    def test_create_owner_command_asks_for_the_password_twice(self):
        with patch("account.management.commands.create_owner.getpass", side_effect=[TEST_PASSWORD, TEST_PASSWORD]):
            call_command("create_owner", "ana", "ana@example.com", stdout=StringIO())
        with patch("account.management.commands.create_owner.getpass", side_effect=[TEST_PASSWORD, WRONG_PASSWORD]):
            with self.assertRaises(CommandError):
                call_command("create_owner", "ben", "ben@example.com", stdout=StringIO())
        self.assertEqual(Account.objects.count(), 1)

    def test_there_is_no_public_sign_up(self):
        self.assertEqual(self.post("register").status_code, 404)

    def test_login_with_username_or_email_in_any_case(self):
        user = self.create()["user"]
        for name in ["ana", "ANA", " ANA@EXAMPLE.COM "]:
            with self.subTest(name=name):
                self.assertEqual(self.login(name)["user"], user)

    def test_login_errors_do_not_reveal_accounts(self):
        self.create()
        for name in ["ana", "missing", "ana' OR 1=1 --"]:
            result = self.post("login", {"username": name, "password": WRONG_PASSWORD}).json()
            self.assertEqual(result, {"error": messages.LOGIN_FAILED})

    def test_login_is_limited_per_name(self):
        self.create()
        for _ in range(10):
            self.post("login", {"username": "ana", "password": WRONG_PASSWORD})
        self.assertEqual(self.login()["error"], messages.TOO_MANY_LOGINS)

    def test_refresh_then_logout_ends_the_session(self):
        self.create()
        session = self.login()
        refreshed = self.post("refresh-token", {"refresh": session["refresh"]}).json()
        self.assertEqual(self.my_account(refreshed["access"]).status_code, 200)
        self.assertEqual(self.post("logout", {"refresh": session["refresh"]}).json(), {"message": "Logged out successfully"})
        self.assertTrue(self.post("refresh-token", {"refresh": session["refresh"]}).json()["session_ended"])

    def test_password_change_ends_old_sessions(self):
        self.create()
        session = self.login()
        Account.objects.update(password=make_password(WRONG_PASSWORD))
        self.assertEqual(self.my_account(session["access"]).status_code, 401)
        self.assertTrue(self.post("refresh-token", {"refresh": session["refresh"]}).json()["session_ended"])

    def test_my_account_needs_a_valid_access_token(self):
        self.create()
        session = self.login()
        self.assertEqual(self.post("my-account").status_code, 401)
        for token in ["invalid", session["refresh"], str(AccessToken())]:
            self.assertEqual(self.my_account(token).status_code, 401)

    def test_body_must_be_a_json_object(self):
        self.assertEqual(self.post("login", ["ana"]).status_code, 400)

    @patch("account.services.login.find_login_account", side_effect=RuntimeError("hidden detail"))
    def test_unexpected_errors_stay_private(self, _):
        with self.assertLogs("kislapProj.database.endpoint", level="ERROR"):
            result = queries.login({"username": "ana", "password": TEST_PASSWORD})
        self.assertEqual(result, {"error": "Something went wrong. Please try again."})

    def test_health_checks_the_database(self):
        self.assertEqual(self.client.get("/api/health/").json(), {"ok": True})
