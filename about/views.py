from django.http import HttpResponse


def about(request):
    return HttpResponse("Task Manager helps you create and track your tasks.")
