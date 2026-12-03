import json

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from catalog.queries import import_fonts


class Command(BaseCommand):
    help = "Load the fonts that fontlab built into the shop."

    def handle(self, *args, **options):
        manifest_path = settings.PRIVATE_DIR / "fonts" / "manifest.json"
        try:
            manifest = json.loads(manifest_path.read_text())
        except (OSError, ValueError):
            raise CommandError(f"Can't read {manifest_path}. Run fontlab/build_fonts.py first.")
        result = import_fonts(manifest)
        if "error" in result:
            raise CommandError(result["error"])
        self.stdout.write(f"Loaded {result['fonts']} fonts.")
