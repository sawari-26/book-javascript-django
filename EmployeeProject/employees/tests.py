
from django.test import TestCase
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="sawari",
            email="sawari@gmail.com",
            department="aiml",
            salary=200000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "sawari")

    def test_employee_email(self):
        self.assertEqual(self.employee.email, "sawari@gmail.com")

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "aiml")

    def test_employee_salary(self):
        self.assertEqual(float(self.employee.salary), 200000)

    def test_string_representation(self):
        self.assertEqual(str(self.employee), "sawari")
