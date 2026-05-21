from django.shortcuts import render

# Create your views here.
def set_session(request):
    request.session['name']='durgasoft'
    request.session.set_expiry(300)
    return render(request,'set.html')

def get_session(request):
    # session_data = request.session['name']
    session_data = request.session.get('name',default="there is no session data")
    session_age = request.session.get_expiry_age()
    session_data= request.session.get_expiry_date()
    return render(request,'get.html',  
                  {'session_data':session_data,
                   'session_age':session_age,
                   'session_date':session_data})

def del_session(request):
    if 'name' in request.session:
        del request.session['name']
    return render(request,'del.html')  

def page_count_view(request):
    count=request.session.get('count',0)
    newcount=count+1
    request.session['count']=newcount
    return render(request,'pagecount.html',{'count':count})  