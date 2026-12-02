from .models import Revise, Routine


def admin_routine(request):
    routine = Routine.objects.order_by("priority").all() or False
    return {"routine": routine if routine is not False else None}


def admin_revise(request):
    revise = Revise.objects.filter(completed=False).order_by("date") or False
    return {"other_revise": revise if revise is not False else None}
