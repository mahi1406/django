from django.shortcuts import render

# Create your views here.
def my_view(request):
    eid = 1234
    ename = "durga"
    designation = "manager"
    address = "hyderbad"
    salary = 500000
    age = 40
    details = {
        'eid':eid,
        'ename': ename,
        'designation' : designation,
        'address':address,
        'salary':salary,
        'age':age
    }
    return render(request,'index1.html',context=details)