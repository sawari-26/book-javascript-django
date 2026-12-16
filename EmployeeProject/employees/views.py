from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    UpdateView,
)

from .models import Employee


class EmployeeListView(ListView):
    model = Employee
    template_name = 'employees/employee_list.html'
    context_object_name = 'employees'


class EmployeeCreateView(CreateView):
    model = Employee
    fields = [
        'name',
        'email',
        'department',
        'salary',
    ]
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employee_list')


class EmployeeUpdateView(UpdateView):
    model = Employee
    fields = [
        'name',
        'email',
        'department',
        'salary'
    ]
    template_name = 'employees/employee_form.html'
    success_url = reverse_lazy('employee_list')


class EmployeeDeleteView(DeleteView):
    model = Employee
    template_name = 'employees/employee_delete.html'
    success_url = reverse_lazy('employee_list')