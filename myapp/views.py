from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def add(request):
    a = int(request.POST['txtnum1'])
    b = int(request.POST['txtnum2'])
    c = a+b 
    return render(request,'result.html',{'result':c})


    