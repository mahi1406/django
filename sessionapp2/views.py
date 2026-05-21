from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def setsession(request):
    request.session["name"]= "mahi"
    return render(request,'set2.html')

def getsession(request):
    if 'name' in request.session:
        name=request.session['name']
        request.session.modified = True
        return render(request,'get2.html',{'name':name})
    else:
        return HttpResponse("session has expired...")
    
def delsession(request):
    request.session.flush()
    request.session.clear_expired()
    return render(request,'del2.html')
