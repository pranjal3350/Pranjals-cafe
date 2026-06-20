from django.shortcuts import render
from .models import MenuItem
from django.shortcuts import render, get_object_or_404
# Create your views here.

def home(request):
    menu_items = MenuItem.objects.all()
    return render(request, 'home.html', {'menu_items': menu_items})

def menu(request):
    menu_items = MenuItem.objects.all()
    return render(request, 'menu.html', {'menu_items': menu_items})

def checkout(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    return render(request, 'checkout.html', {'item': item})