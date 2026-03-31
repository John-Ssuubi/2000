from django.http import HttpResponse


def index(request):
    return HttpResponse("Welcome to Django")

def about(request):
    return HttpResponse("This is the about page")

def contact(request):
    return HttpResponse("This is the contact page")

def services(request):
    return HttpResponse("This is the services page")

def blog(request):
    return HttpResponse("This is the blog page")

def home(request):
    return HttpResponse("wELCOMEEEEEEEEEEEEEEEEE")
