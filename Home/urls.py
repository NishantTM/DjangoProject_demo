from django.urls import path

from . import views

urlpatterns = [
    
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("info/", views.info, name="info"),
    path("contact/", views.contact, name="contact"),
    
    path("yacht/", views.yacht, name="yacht"),
    path("destination/", views.destination, name="destination"),
    path("seashutle/", views.sea, name="sea"),
    path("mapsection/", views.mapsection, name="mapsection"),
       
]
