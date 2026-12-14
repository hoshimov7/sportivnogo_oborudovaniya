from django.contrib import admin
from .models import Users, Prokat, Warehouse

# Register your models here.
admin.site.register([Users, Prokat, Warehouse])
