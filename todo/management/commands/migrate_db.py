# todo/management/commands/migrate_db.py
from django.core.management.base import BaseCommand
from todo import db

class Command(BaseCommand):
    help = "Initialize DB (create tasks table)"

    def handle(self, *args, **kwargs):
        db.init_db()
        self.stdout.write(self.style.SUCCESS("DB initialized"))
