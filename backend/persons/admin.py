from django.contrib import admin

from .models import Veteran, VeteranDocument


class VeteranDocumentInline(admin.TabularInline):
    model = VeteranDocument
    extra = 0


@admin.register(Veteran)
class VeteranAdmin(admin.ModelAdmin):
    list_display = (
        "vis_number",
        "full_name",
        "phone",
        "settlement",
        "veteran_status",
        "ubd",
        "is_archived",
    )

    list_filter = (
        "settlement",
        "veteran_status",
        "ubd",
        "support_status",
        "is_archived",
    )

    search_fields = (
        "vis_number",
        "full_name",
        "phone",
        "registered_address",
        "actual_address",
    )

    ordering = (
        "full_name",
    )

    readonly_fields = (
        "vis_number",
        "created_at",
        "updated_at",
    )

    inlines = (
        VeteranDocumentInline,
    )


@admin.register(VeteranDocument)
class VeteranDocumentAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "veteran",
        "uploaded_at",
    )

    search_fields = (
        "title",
        "veteran__vis_number",
        "veteran__full_name",
    )

    ordering = (
        "-uploaded_at",
    )