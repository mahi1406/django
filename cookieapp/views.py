from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime,timedelta

# Create your views here.
def set_cookie(request):
    response = HttpResponse("<h2>cookie has set</h2>")
    # response.set_cookie("city","hyderbad")
    # response.set_cookie("city","hyderbad",max_age=120)
    response.set_cookie("mycity","guntur",expires=datetime.utcnow()+timedelta(days=3))
    return response

def get_cookie(request):
    # cookie_data = request.COOKIES.get['city']
    cookie_data = request.COOKIES.get('mycity',"ther is no data")
    response = HttpResponse("<h2> cookie data:"+cookie_data+"</h2>")
    return response

def del_cookie(request):
    response = HttpResponse("<h2> cookie has deleted</h2>")
    response.delete_cookie("city")
    return response

def count_view(request):
    if 'count' in request.COOKIES:
        newcount= int(request.COOKIES['count':newcount])+1
    else:
        newcount=1
    response=render(request,'count.html',{'count':newcount})  
    response.set_cookie('count',newcount)      
    return response
