from django.shortcuts import render


# Create your views here.

def home(request):
    context = {
        "title": "Currency Exchange Service",
        "message": "Welcome! Convert currencies easily with Django."
    }
    return render(request, "home.html", context)