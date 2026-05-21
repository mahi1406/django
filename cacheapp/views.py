from django.shortcuts import render
from django.views.decorators.cache import cache_page

# Create your views here.
@cache_page(30)
def v1(request):
    return render(request,'cachepage.html')

def v2(request):
    return render(request,'cachepage1.html')
