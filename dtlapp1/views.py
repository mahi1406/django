from django.shortcuts import render
from datetime import *

# Create your views here.
def my_view(request):
    return render(request,'index2.html',{'names':["sai","mahi","anusha","varshitha"]})


def dt_view(request):
    dt = datetime.now()
    return render(request,'dt.html',{'dt':dt})
