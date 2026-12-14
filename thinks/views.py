from django.shortcuts import render
from .models import Warehouse

# Create your views here.
def sklad(request):
    post = Warehouse.objects.all()
    return render(request, 'thinks/sklad_list.html', {'post':post})
