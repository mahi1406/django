from django.shortcuts import render
from modelapp.models import Employee

# Create your views here.
def get_emp_data(request):
    emp = Employee.objects.all()
    return render(request,'employee_data.html',{'emp':emp})