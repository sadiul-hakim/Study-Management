from django.contrib import admin, messages
from django.db import transaction
from django.utils.translation import gettext_lazy as _

from .models import Book, Chapter, Genre, Lend, StudyNote

# Register your models here.


class ChapterInline(admin.TabularInline):
    model = Chapter
    extra = 1


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "priority")
    list_filter = ("priority",)
    search_fields = ("title",)
    list_per_page = 25

    inlines = [ChapterInline]


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    list_per_page = 25


@admin.register(StudyNote)
class StudyNoteAdmin(admin.ModelAdmin):
    list_display = ("book", "page", "note")
    list_select_related = ("book",)
    search_fields = (
        "book",
        "note",
    )
    list_filter = (
        "book",
        "chapter",
    )
    list_per_page = 25


@admin.register(Lend)
class LendAdmin(admin.ModelAdmin):
    list_display = ("book", "receiver", "date", "return_date")
    list_select_related = ("book",)
    search_fields = (
        "book",
        "receiver",
    )
    list_filter = ("receiver",)
    list_per_page = 25
