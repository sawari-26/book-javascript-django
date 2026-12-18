from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('menu/', views.menu_list, name='menu'),
    path('menu/add/', views.add_menu, name='add_menu'),
    path('menu/delete/<int:id>/', views.delete_menu, name='delete_menu'),
    path('customers/', views.customers, name='customers'),
    path('customers/add/', views.add_customer, name='add_customer'),
    path('orders/', views.orders, name='orders'),
    path('orders/add/', views.add_order, name='add_order'),
]