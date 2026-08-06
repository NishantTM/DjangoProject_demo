from django.contrib import admin

# Register your models here.

from .models import Staff
from.models import Cashier
from.models import Customer


admin.site.register(Staff)
admin.site.register(Cashier)
admin.site.register(Customer)