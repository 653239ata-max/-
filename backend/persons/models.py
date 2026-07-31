from django.db import models
from django.core.validators import RegexValidator


class Settlement(models.TextChoices):
    STANISLAVCHYK = "stanislavchyk", "с. Станіславчик"
    MATUSIV = "matusiv", "с. Матусів"


class VeteranStatus(models.TextChoices):
    MILITARY = "military", "Військовослужбовець"
    VETERAN = "veteran", "Ветеран"
    DEMOBILIZED = "demobilized", "Демобілізований"
    DECEASED = "deceased", "Загиблий"
    MISSING = "missing", "Зниклий безвісти"
    CAPTIVE = "captive", "Полонений"
    FAMILY_DECEASED = "family_deceased", "Член сім'ї загиблого"
    FAMILY_MILITARY = "family_military", "Член сім'ї військовослужбовця"
    OTHER = "other", "Інше"


class SupportStatus(models.TextChoices):
    NOT_STARTED = "not_started", "Не розпочато"
    IN_PROGRESS = "in_progress", "У роботі"
    COMPLETED = "completed", "Завершено"
    SUSPENDED = "suspended", "Призупинено"


class SupportType(models.TextChoices):
    SOCIAL = "social", "Соціальний"
    MEDICAL = "medical", "Медичний"
    PSYCHOLOGICAL = "psychological", "Психологічний"
    LEGAL = "legal", "Юридичний"
    REHABILITATION = "rehabilitation", "Реабілітація"
    PROSTHETICS = "prosthetics", "Протезування"
    EMPLOYMENT = "employment", "Працевлаштування"
    EDUCATION = "education", "Освіта"
    HUMANITARIAN = "humanitarian", "Гуманітарна допомога"
    HOUSING = "housing", "Житлові питання"
    PENSION = "pension", "Пенсійне забезпечення"
    BENEFITS = "benefits", "Пільги"
    OTHER = "other", "Інше"


PHONE_VALIDATOR = RegexValidator(
    regex=r"^\+?[0-9]{10,15}$",
    message="Введіть коректний номер телефону."
)


class Veteran(models.Model):
    vis_number = models.CharField(
        "Номер ВІС",
        max_length=20,
        unique=True,
        blank=True,
    )

    full_name = models.CharField(
        "ПІБ",
        max_length=255
    )

    birth_date = models.DateField(
        "Дата народження"
    )

    phone = models.CharField(
        "Телефон",
        max_length=20,
        validators=[PHONE_VALIDATOR]
    )

    settlement = models.CharField(
        "Населений пункт",
        max_length=30,
        choices=Settlement.choices
    )

    registered_address = models.CharField(
        "Адреса реєстрації",
        max_length=500
    )

    actual_address = models.CharField(
        "Фактичне місце проживання",
        max_length=500
    )

    veteran_status = models.CharField(
        "Статус",
        max_length=40,
        choices=VeteranStatus.choices
    )

    service_start = models.DateField(
        "Дата початку служби",
        blank=True,
        null=True
    )

    service_end = models.DateField(
        "Дата завершення служби",
        blank=True,
        null=True
    )

    ubd = models.BooleanField(
        "УБД",
        default=False
    )

    support_types = models.JSONField(
        "Види супроводу",
        default=list,
        blank=True
    )

    support_status = models.CharField(
        "Статус супроводу",
        max_length=30,
        choices=SupportStatus.choices,
        default=SupportStatus.NOT_STARTED
    )

    support_start = models.DateField(
        "Дата початку супроводу",
        blank=True,
        null=True
    )

    support_end = models.DateField(
        "Дата завершення супроводу",
        blank=True,
        null=True
    )

    notes = models.TextField(
        "Примітка",
        blank=True
    )

    is_archived = models.BooleanField(
        "В архіві",
        default=False
    )

    created_at = models.DateTimeField(
        "Створено",
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        "Оновлено",
        auto_now=True
    )

    class Meta:
        verbose_name = "Особа"
        verbose_name_plural = "Особи"
        ordering = ["full_name"]

    def save(self, *args, **kwargs):
        is_new = self.pk is None

        super().save(*args, **kwargs)

        if is_new and not self.vis_number:
            self.vis_number = f"VIS-{self.pk:06d}"
            super().save(update_fields=["vis_number"])

    def __str__(self):
        if self.vis_number:
            return f"{self.vis_number} - {self.full_name}"
        return self.full_name


class VeteranDocument(models.Model):
    veteran = models.ForeignKey(
        Veteran,
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name="Особа"
    )

    title = models.CharField(
        "Назва документа",
        max_length=255
    )

    file = models.FileField(
        "Файл",
        upload_to="veterans/"
    )

    uploaded_at = models.DateTimeField(
        "Дата завантаження",
        auto_now_add=True
    )

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документи"
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.title