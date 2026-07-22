from django.contrib import admin

from .models import Veteran, VeteranDocument


class VeteranDocumentInline(admin.TabularInline):
    model = VeteranDocument
    extra = 0


@admin.register(Veteran)
class VeteranAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "birth_date",
        "phone",
        "settlement",
        "veteran_status",
        "ubd",
    )

    list_filter = (
        "settlement",
        "veteran_status",
        "ubd",
        "support_status",
    )

    search_fields = (
        "full_name",
        "phone",
        "registered_address",
        "actual_address",
    )

    ordering = ("full_name",)

    inlines = (VeteranDocumentInline,)


@admin.register(VeteranDocument)
class VeteranDocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "veteran",
        "uploaded_at",
    )

    search_fields = (
        "title",
        "veteran__full_name",
    )

    ordering = ("-uploaded_at",)