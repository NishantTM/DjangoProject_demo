from django.shortcuts import render,redirect, get_object_or_404
from.models import Staff
from.models import Cashier

from.models import Customer
# Create your views here.

def home(request):
    staffs = Staff.objects.all()
    return render (request, "home_page.html",{"staffs":staffs})

def cash_page(request):
    
    cashiers = Cashier.objects.all()
    return render (request, "cashier_page.html",{"cashiers":cashiers})


def customer_page(request):
    
    customers = Customer.objects.all()
    return render (request, "customer_page.html",{"customers": customers})
    

def staff_create(request):
    if request.method == "POST":
        Staff.objects.create(
            name=request.POST.get("name"),
            age=request.POST.get("age"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            address=request.POST.get("address"),
        )
        return redirect("home")

    return render(request, "add_staff.html")

def staff_update(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == "POST":
        staff.name = request.POST.get("name")
        staff.age = request.POST.get("age")
        staff.email = request.POST.get("email")
        staff.phone = request.POST.get("phone")
        staff.address = request.POST.get("address")
        staff.save()

        return redirect("home")

    return render(request, "edit_staff.html", {"staff": staff})

# Delete (Delete staff)
def staff_delete(request, id):
    staff = get_object_or_404(Staff, id=id)

    if request.method == "POST":
        staff.delete()
        return redirect("home")

    return render(request, "delete_staff.html", {"staff": staff})


# For Cashier
def create_cashier(request):
    if request.method == "POST":
        Cashier.objects.create(
            name = request.POST.get("name"),
            age = request.POST.get("age"),
            salary = request.POST.get("salary"),
            phone = request.POST.get("phone"),
            address = request.POST.get("address"),
        )
        
        return redirect("cash_page")
    
    return render(request,"add_cashier.html")
    
    
def cashier_update(request, id):
    cashier = get_object_or_404(Cashier, id=id)

    if request.method == "POST":
        cashier.name = request.POST.get("name")
        cashier.age = request.POST.get("age")
        cashier.salary = request.POST.get("salary")
        cashier.phone = request.POST.get("phone")
        cashier.address = request.POST.get("address")

        cashier.save()
        
        return redirect("cash_page")
    
    return render(request, "update_cashier.html", {"cashier": cashier})


# delete cashier
def cashier_del(request, id):
    cashier = get_object_or_404(Cashier, id=id)
    
    if request.method == "POST":
        cashier.delete()
        return redirect("cash_page")
    
    return render(request, "delete_cashier.html", {"cashier":cashier})

        
        