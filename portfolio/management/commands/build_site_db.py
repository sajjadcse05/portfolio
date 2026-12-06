import sqlite3

from django.conf import settings
from django.core.management.base import BaseCommand

# Tables that must never go online: admin logins, sessions and contact messages.
PRIVATE_TABLES = [
    "auth_user_groups", "auth_user_user_permissions", "auth_user",
    "django_admin_log", "django_session", "portfolio_contactmessage",
]


class Command(BaseCommand):
    help = ("Copy your content from db.sqlite3 into site.sqlite3 (the database the live site uses), "
            "without admin passwords, sessions or contact messages. Run it after editing in /admin, "
            "then push to GitHub.")

    def handle(self, *args, **options):
        src_path = settings.BASE_DIR / "db.sqlite3"
        dst_path = settings.BASE_DIR / "site.sqlite3"
        dst_path.unlink(missing_ok=True)

        src = sqlite3.connect(src_path)
        dst = sqlite3.connect(dst_path)
        src.backup(dst)
        src.close()

        for table in PRIVATE_TABLES:
            dst.execute(f'DELETE FROM "{table}"')
        dst.commit()
        dst.execute("VACUUM")
        dst.close()
        self.stdout.write(self.style.SUCCESS(f"Wrote {dst_path.name} (no passwords or messages)."))
