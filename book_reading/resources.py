from import_export import resources
from .models import ReadingPlan, Revise, WritingPlan


class ReadingPlanResource(resources.ModelResource):
    class Meta:
        model = ReadingPlan
        fields = (
            "id",
            "course",
            "book",
            "chapter",
            "start_around",
            "priority",
            "order",
            "note",
        )


class ReviseResource(resources.ModelResource):
    class Meta:
        model = Revise
        fields = ("id", "book", "chapter", "possible_date", "priority", "order", "note")


class WritingPlanResource(resources.ModelResource):
    class Meta:
        model = WritingPlan
        fields = ("id", "book", "chapter", "possible_date", "priority", "note")
