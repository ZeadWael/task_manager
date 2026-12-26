from django.http import HttpResponse


def contact(request):
    return HttpResponse("Contact us at: your contact info here")