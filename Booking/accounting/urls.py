from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    
    path("cashier", views.cash_page, name="cash_page"),
    
    path("customer", views.customer_page, name="customer_page"),    
    path("add/", views.staff_create, name="staff_create"),
    path("staff/edit/<int:id>/", views.staff_update, name="staff_update"),
    path("staff/delete/<int:id>/", views.staff_delete, name="staff_delete"),
    path("cashier/", views.create_cashier, name="create_cashier"),
    path("cashier/edit/<int:id>/", views.cashier_update, name="cashier_update"),
    path("cashier/delete/<int:id>/", views.cashier_del, name="cashier_del"),    

]
