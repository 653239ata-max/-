from datetime import datetime

from django.core.management.base import BaseCommand
from openpyxl import load_workbook

from veterans.models import Veteran


class Command(BaseCommand):
    help = "Імпорт ветеранів з Excel"

    def add_arguments(self, parser):
        parser.add_argument("file", type=str)

    def handle(self, *args, **options):

        wb = load_workbook(options["file"])
        ws = wb["01_Реєстр_осіб"]

        headers = [cell.value for cell in ws[1]]

        created = 0
        updated = 0

        for row in ws.iter_rows(min_row=2, values_only=True):

            data = dict(zip(headers, row))

            birth_date = None
            value = data.get("Дата народження")

            if isinstance(value, datetime):
                birth_date = value.date()

            tax_number = str(data.get("РНОКПП") or "").strip()

            defaults = {
                "last_name": data.get("Прізвище") or "",
                "first_name": data.get("Ім'я") or "",
                "middle_name": data.get("По батькові") or "",
                "birth_date": birth_date,
                "phone": str(data.get("Телефон") or ""),
                "community": data.get("Громада") or "",
                "settlement": data.get("Населений пункт") or "",
                "tax_number": tax_number,
            }

            if tax_number:
                veteran, was_created = Veteran.objects.update_or_create(
                    tax_number=tax_number,
                    defaults=defaults,
                )
            else:
                veteran, was_created = Veteran.objects.get_or_create(
                    last_name=defaults["last_name"],
                    first_name=defaults["first_name"],
                    middle_name=defaults["middle_name"],
                    birth_date=defaults["birth_date"],
                    defaults=defaults,
                )

            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Готово! Створено: {created}, оновлено: {updated}"
            )
        )
        
