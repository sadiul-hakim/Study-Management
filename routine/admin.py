from django.contrib import admin

from .models import Revise, Routine, RoutineType


# Register your models here.
@admin.register(RoutineType)
class RoutineTypeAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "description",
    )
    search_fields = ("name",)
    list_per_page = 25


@admin.register(Routine)
class RoutineAdmin(admin.ModelAdmin):
    list_display = (
        "topic",
        "type__name",
        "start_date",
        "steps",
        "possible_end_date",
        "priority",
        "status",
        "current_stage",
        "remark",
    )
    list_select_related = ("type",)
    list_filter = (
        "type__name",
        "status",
        "priority",
    )
    search_fields = (
        "topic",
        "type__name",
        "steps",
    )
    list_editable = (
        "status",
        "priority",
    )
    list_per_page = 25


@admin.register(Revise)
class ReviseAdmin(admin.ModelAdmin):
    list_display = (
        "routine",
        "topic",
        "page",
        "date",
        "order",
        "completed",
        "remark",
    )
    list_filter = (
        "routine__topic",
        "completed",
        "date",
    )
    list_editable = ("completed",)
    search_fields = ("topic",)
    list_per_page = 25
