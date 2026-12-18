from django.shortcuts import render, redirect, get_object_or_404
from .models import MenuItem, Customer, Order
from .forms import MenuItemForm, CustomerForm, OrderForm

def dashboard(request):
    return render(request, 'cafe/dashboard.html', {
        'items': MenuItem.objects.count(),
        'customers': Customer.objects.count(),
        'orders': Order.objects.count(),
        'sales': sum(o.total for o in Order.objects.all())
    })

def menu_list(request):
    items = MenuItem.objects.all()
    return render(request, 'cafe/menu.html', {'items': items})

def add_menu(request):
    form = MenuItemForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('menu')

    return render(request, 'cafe/form.html', {'form': form, 'title': 'Add Menu Item'})

def delete_menu(request, id):
    item = get_object_or_404(MenuItem, id=id)

    if request.method == 'POST':
        item.delete()

    return redirect('menu')

def customers(request):
    data = Customer.objects.all()
    return render(request, 'cafe/customers.html', {'customers': data})

def add_customer(request):
    form = CustomerForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('customers')

    return render(request, 'cafe/form.html', {'form': form, 'title': 'Add Customer'})

def orders(request):
    data = Order.objects.all().order_by('-order_date')
    return render(request, 'cafe/orders.html', {'orders': data})

def add_order(request):
    form = OrderForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('orders')

    return render(request, 'cafe/form.html', {'form': form, 'title': 'New Order'})