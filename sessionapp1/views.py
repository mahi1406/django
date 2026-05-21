from django.shortcuts import render

# Create your views here.
def setsession(request):
    request.session.set_test_cookie()
    return render(request,'set1.html')

def checksession(request):
    if request.session.test_cookie_worked():
        print("cookie are working properly")
    else:
        print("user browser not supporting cookie")
    return render(request,'check html')

def deletesession(request):
    request.session.delete_test_cookie()
    return render(request,'deli.html')        
