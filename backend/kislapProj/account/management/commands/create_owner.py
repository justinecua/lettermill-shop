from getpass import getpass

from django.core.management.base import BaseCommand, CommandError

from account.queries import create_owner


class Command(BaseCommand):
    help = "Create an account that can sign in to the dashboard."

    def add_arguments(self, parser):
        parser.add_argument("username")
        parser.add_argument("email_address")

    def handle(self, *args, **options):
        password = getpass("Password: ")
        if password != getpass("Password again: "):
            raise CommandError("The passwords don't match.")
        result = create_owner({
            "username": options["username"],
            "email_address": options["email_address"],
            "password": password,
        })
        if "error" in result:
            raise CommandError(result["error"])
        self.stdout.write(f"Created {result['user']['username']}.")
