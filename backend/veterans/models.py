from django.db import models


class Gender(models.TextChoices):
    MALE = "M", "Чоловіча"
    FEMALE = "F", "Жіноча"


class Category(models.TextChoices):
    VETERAN = "veteran", "Ветеран"
    FAMILY_FALLEN = "family_fallen", "Член сім'ї загиблого"
    FAMILY_MISSING = "family_missing", "Член сім'ї безвісти зниклого"
    FAMILY_POW = "family_pow", "Член сім'ї полоненого"
    DISABILITY = "disability", "Особа з інвалідністю внаслідок війни"
    MILITARY = "military", "Діючий військовослужбовець"
    OTHER = "other", "Інше"


class Status(models.TextChoices):
    ACTIVE = "active", "Активний"
    MOVED = "moved", "Вибув"
    DECEASED = "deceased", "Помер"
    ARCHIVED = "archived", "Архів"


class Veteran(models.Model):
    last_name = models.CharField("Прізвище", max_length=100)

    first_name = models.CharField("Ім'я", max_length=100)

    middle_name = models.CharField(
        "По батькові",
        max_length=100,
        blank=True,
    )

    category = models.CharField(
        "Категорія",
        max_length=30,
        choices=Category.choices,
        default=Category.VETERAN,
    )

    status = models.CharField(
        "Статус",
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE,
    )

    birth_date = models.DateField(
        "Дата народження",
        null=True,
        blank=True,
    )

    gender = models.CharField(
        "Стать",
        max_length=1,
        choices=Gender.choices,
        blank=True,
    )

    tax_number = models.CharField(
        "РНОКПП",
        max_length=20,
        blank=True,
    )

    passport = models.CharField(
        "Паспорт",
        max_length=50,
        blank=True,
    )

    phone = models.CharField(
        "Телефон",
        max_length=255,
        blank=True,
    )

    email = models.EmailField(
        "Email",
        blank=True,
    )

    registered_address = models.TextField(
        "Адреса реєстрації",
        blank=True,
    )

    actual_address = models.TextField(
        "Адреса проживання",
        blank=True,
    )

    community = models.CharField(
        "Громада",
        max_length=150,
        blank=True,
    )

    settlement = models.CharField(
        "Населений пункт",
        max_length=150,
        blank=True,
    )

    notes = models.TextField(
        "Примітки",
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Особа"
        verbose_name_plural = "Реєстр осіб"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"{self.last_name} {self.first_name} {self.middle_name}".strip()


class MilitaryService(models.Model):
    veteran = models.ForeignKey(
        Veteran,
        on_delete=models.CASCADE,
        related_name="services",
        verbose_name="Особа",
    )

    unit = models.CharField("Військова частина", max_length=255, blank=True)
    position = models.CharField("Посада", max_length=255, blank=True)
    rank = models.CharField("Звання", max_length=100, blank=True)

    start_date = models.DateField(null=True, blank=True, verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата завершення")

    class Meta:
        verbose_name = "Військова служба"
        verbose_name_plural = "Військова служба"

    def __str__(self):
        return f"{self.veteran} ({self.unit})"


class VeteranDocument(models.Model):
    veteran = models.ForeignKey(
        Veteran,
        on_delete=models.CASCADE,
        related_name="documents",
        verbose_name="Особа",
    )

    document_type = models.CharField("Тип документа", max_length=150)
    series = models.CharField("Серія", max_length=50, blank=True)
    number = models.CharField("Номер", max_length=100, blank=True)
    issue_date = models.DateField("Дата видачі", null=True, blank=True)
    issuer = models.CharField("Ким виданий", max_length=255, blank=True)

    file = models.FileField(
        "Скан документа",
        upload_to="documents/",
        blank=True,
        null=True,
    )

    class Meta:
        verbose_name = "Документ"
        verbose_name_plural = "Документи"

    def __str__(self):
        return f"{self.document_type} - {self.veteran}"