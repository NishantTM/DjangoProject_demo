from django.shortcuts import render
from.models import Staff
from.models import Cashier
# Create your views here.

def home(request):
    staffs = Staff.objects.all()
        
    return render (request, "home_page.html")



def cash_page(request):
    
    cashiers = Cashier.objects.all()
    
    return render (request, "cashier_page.html",{"cashiers":cashiers})

    
    

    
    
    
