from django.db import models
from django.utils.translation import gettext_lazy as _


# Create your models here.
class RoutineType(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class Routine(models.Model):
    LOW = 1
    MEDIUM = 2
    HIGH = 3

    PRIORITY_CHOICES = [
        (LOW, _("Low")),
        (MEDIUM, _("Medium")),
        (HIGH, _("High")),
    ]

    NOT_STARTED = 1
    IN_PROGRESS = 2
    POSTPONED = 3
    COMPLETED = 4

    PROGRESS_CHOICES = [
        (NOT_STARTED, _("Not Started")),
        (IN_PROGRESS, _("In Progress")),
        (POSTPONED, _("Postponed")),
        (COMPLETED, _("Completed")),
    ]

    type = models.ForeignKey(RoutineType, on_delete=models.CASCADE)
    topic = models.CharField(max_length=100)
    start_date = models.DateField()
    possible_end_date = models.DateField()
    steps = models.CharField(max_length=100)
    current_stage = models.CharField(max_length=100, null=True, blank=True)
    remark = models.TextField(null=True, blank=True)
    priority = models.IntegerField(
        _("Priority"), choices=PRIORITY_CHOICES, default=MEDIUM
    )
    status = models.IntegerField(
        _("Status"), choices=PROGRESS_CHOICES, default=NOT_STARTED
    )

    def __str__(self):
        return f"{self.topic} / {self.type.name}"


class Revise(models.Model):
    routine = models.ForeignKey(Routine, on_delete=models.CASCADE)
    topic = models.CharField(max_length=100)
    page = models.IntegerField(default=0, null=True, blank=True)
    date = models.DateField()
    completed = models.BooleanField(default=False)
    remark = models.TextField(null=True, blank=True)
    order = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return f"{self.routine} / {self.topic}"
