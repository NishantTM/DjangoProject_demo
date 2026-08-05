from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    
    path("cashier", views.cash_page, name="cash_page")

]
