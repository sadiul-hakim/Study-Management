from datetime import timedelta

from django.contrib import admin, messages
from django.db import transaction
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from import_export.admin import ImportExportModelAdmin

from .models import Book, Chapter, Course, ReadingPlan, Revise, StudyNote, WritingPlan
from .resources import ReadingPlanResource, ReviseResource, WritingPlanResource

# Models


class ChapterInline(admin.TabularInline):
    model = Chapter
    extra = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "priority")
    list_select_related = ("course",)
    list_filter = ("priority", "course")
    search_fields = ("title",)
    list_per_page = 25

    inlines = [ChapterInline]


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "current",
        "description",
    )
    search_fields = ("name",)
    list_editable = ("current",)
    list_per_page = 25


@admin.register(ReadingPlan)
class ReadingPlanAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_class = ReadingPlanResource
    list_display = (
        "course",
        "book",
        "chapter",
        "start_around",
        "priority",
        "order",
        "note",
    )
    list_select_related = ("course", "book", "chapter")
    list_filter = (
        "course",
        "book",
        "priority",
        ("start_around", admin.DateFieldListFilter),
    )
    search_fields = ("course__name", "book__title", "note")
    list_per_page = 25
    actions = ["move_to_revise", "move_to_writing_plan", "copy_entry"]

    @admin.action(description=_("Move to Revise"))
    def move_to_revise(self, request, queryset):
        target_date = timezone.localdate() + timedelta(days=5)
        count = 0
        with transaction.atomic():
            for plan in queryset:
                Revise.objects.create(
                    book=plan.book,
                    chapter=plan.chapter,
                    priority=plan.priority,
                    possible_date=target_date,
                    order=0,
                    note=plan.note or "",
                )
                count += 1
            queryset.delete()

        self.message_user(
            request,
            _(
                "Successfully moved %(count)d Reading Plan(s) to Revise (Scheduled for %(date)s)."
            )
            % {
                "count": count,
                "date": target_date,
            },
            messages.SUCCESS,
        )

    @admin.action(description=_("Move to Writing Plan"))
    def move_to_writing_plan(self, request, queryset):
        target_date = timezone.localdate() + timedelta(days=5)
        count = 0
        with transaction.atomic():
            for plan in queryset:
                WritingPlan.objects.create(
                    book=plan.book,
                    chapter=plan.chapter,
                    priority=plan.priority,
                    possible_date=target_date,
                    note=plan.note or "",
                )
                count += 1
            queryset.delete()

        self.message_user(
            request,
            _(
                "Successfully moved %(count)d Reading Plan(s) to Writing Plan (Scheduled for %(date)s)."
            )
            % {
                "count": count,
                "date": target_date,
            },
            messages.SUCCESS,
        )

    @admin.action(description=_("Copy"))
    def copy_entry(self, request, queryset):
        count = 0
        with transaction.atomic():
            for obj in queryset:
                obj.pk = None
                obj.save()
                count += 1

        self.message_user(
            request,
            _("Successfully duplicated %(count)d Reading Plan(s).") % {"count": count},
            messages.SUCCESS,
        )


@admin.register(Revise)
class ReviseAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_class = ReviseResource
    list_display = ("book", "chapter", "possible_date", "priority", "order", "note")
    list_select_related = ("book", "chapter")
    list_filter = (
        "book",
        "priority",
        ("possible_date", admin.DateFieldListFilter),
    )
    search_fields = ("book__title", "note")
    list_per_page = 25
    actions = ["move_to_writing_plan", "copy_entry"]

    @admin.action(description=_("Move to Writing Plan"))
    def move_to_writing_plan(self, request, queryset):
        target_date = timezone.localdate() + timedelta(days=5)
        count = 0
        with transaction.atomic():
            for revise in queryset:
                WritingPlan.objects.create(
                    book=revise.book,
                    chapter=revise.chapter,
                    priority=revise.priority,
                    possible_date=target_date,
                    note=revise.note or "",
                )
                count += 1
            queryset.delete()

        self.message_user(
            request,
            _(
                "Successfully moved %(count)d Revise record(s) to Writing Plan (Scheduled for %(date)s)."
            )
            % {
                "count": count,
                "date": target_date,
            },
            messages.SUCCESS,
        )

    @admin.action(description=_("Copy"))
    def copy_entry(self, request, queryset):
        count = 0
        with transaction.atomic():
            for obj in queryset:
                obj.pk = None
                obj.save()
                count += 1

        self.message_user(
            request,
            _("Successfully duplicated %(count)d Revise record(s).") % {"count": count},
            messages.SUCCESS,
        )


@admin.register(StudyNote)
class StudyNoteAdmin(admin.ModelAdmin):
    list_display = ("book", "page", "note")
    list_select_related = ("book",)
    search_fields = (
        "book",
        "note",
    )
    list_filter = ("book",)
    list_per_page = 25


@admin.register(WritingPlan)
class WritingPlanAdmin(ImportExportModelAdmin, admin.ModelAdmin):
    resource_class = WritingPlanResource
    list_display = ("book", "chapter", "possible_date", "priority", "note")
    list_select_related = ("book", "chapter")
    list_filter = (
        "book",
        "priority",
        ("possible_date", admin.DateFieldListFilter),
    )
    search_fields = ("book__title", "note")
    list_per_page = 25
    actions = ["copy_entry"]

    @admin.action(description=_("Copy"))
    def copy_entry(self, request, queryset):
        count = 0
        with transaction.atomic():
            for obj in queryset:
                obj.pk = None
                obj.save()
                count += 1

        self.message_user(
            request,
            _("Successfully duplicated %(count)d Writing Plan(s).") % {"count": count},
            messages.SUCCESS,
        )
