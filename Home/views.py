from django.shortcuts import render

# Create your views here.

def home(request):
    return render (request, "home_page.html")

def about(request):
    return render (request, "about_page.html")

def info(request):
    return render (request, "informationPage.html")

def sea(request):
    return render (request, "seathuttle_page.html")

def yacht(request):
    return render (request, "yachtscruise_section.html")

def destination(request):
    return render (request, "destination_page.html")

def contact(request):
    return render (request, "contact_section.html")

def mapsection(request):
    return render (request, "mapsection.html")

