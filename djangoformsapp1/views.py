from django.shortcuts import render
from djangoformsapp1.models import Manager
from djangoformsapp1.forms import ManagerForms
from django.contrib import messages

# Create your views here.
def manager_view(request):
    if request.method == 'POST':
        form = ManagerForms(request.POST)
        if form .is_valid():
            nm = form.cleaned_data['name']
            ad = form.cleaned_data['address']
            ml = form.cleaned_data['mail']
            ag = form.cleaned_data['age']
            m = Manager(name=nm,address=ad,mail=ml,age=ag)
            m.save()
            # messages.add_message(request,messages.SUCCESS,"manager record created successfully")
           # m = Manager(id=2,name=nm,address=ad,mail=ml,age=ag)
            #m.save()
            #manager.add_message(request,"please ener correct details") 
            m = Manager(id=2)
            m.delete()
            messages.add_message(request,messages.SUCCESS,"manager deleted sucessfully")
        else:
            messages.info(request,"please enter the detalils correctly")
    else:
        form = ManagerForms() 
    return render(request,'manager_form.html',{'form':form})   



def get_manager_details(request):
    manager = Manager.objects.all()
    return render(request,'manager_data.html',{'manager':manager})