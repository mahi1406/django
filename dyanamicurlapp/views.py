from django.shortcuts import render

# Create your views here.
def my_home(request):
    return render(request,'myhome.html')

def emp_details(request,emp_id):
    if emp_id == 1:
        emp={'id':emp_id,'name':'mahi'}
    if emp_id == 2: 
        emp={'id':emp_id,'name':'anu'}
    if emp_id == 3: 
        emp={'id':emp_id,'name':'varshi'}  
    if emp_id == 4: 
        emp={'id':emp_id,'name':'puppy'}     
    return render(request,'employee.html',emp)

    