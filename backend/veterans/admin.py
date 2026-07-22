from django.contrib import admin

from .models import Veteran, MilitaryService, VeteranDocument


class MilitaryServiceInline(admin.TabularInline):
    model = MilitaryService
    extra = 0


class VeteranDocumentInline(admin.TabularInline):
    model = VeteranDocument
    extra = 0


@admin.register(Veteran)
class VeteranAdmin(admin.ModelAdmin):
    list_display = (
        "last_name",
        "first_name",
        "middle_name",
        "category",
        "status",
        "birth_date",
        "community",
        "settlement",
        "phone",
    )

    list_filter = (
        "category",
        "status",
        "community",
        "settlement",
        "gender",
    )

    search_fields = (
        "last_name",
        "first_name",
        "middle_name",
        "tax_number",
        "phone",
    )

    inlines = (
        MilitaryServiceInline,
        VeteranDocumentInline,
    )


@admin.register(MilitaryService)
class MilitaryServiceAdmin(admin.ModelAdmin):
    list_display = (
        "veteran",
        "unit",
        "position",
        "rank",
        "start_date",
        "end_date",
    )


@admin.register(VeteranDocument)
class VeteranDocumentAdmin(admin.ModelAdmin):
    list_display = (
        "veteran",
        "document_type",
        "series",
        "number",
        "issue_date",
    )