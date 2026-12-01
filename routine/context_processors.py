from .models import Routine


def admin_routine(request):
    routine = Routine.objects.order_by("priority").all() or False
    return {"routine": routine if routine is not False else None}
