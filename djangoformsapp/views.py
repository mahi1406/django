from django.shortcuts import render
from djangoformsapp.forms import StudentForm

# Create your views here.
def student_view(request):
    if request.method == 'POST':
       form = StudentForm(request.POST)
       if form.is_valid():
           print("student name:",form.cleaned_data['name'])
           print("student address:",form.cleaned_data['address'])
           print("student mail:",form.cleaned_data['mail'])
           print("student age:",form.cleaned_data['age'])
           print("student password:",form.cleaned_data['password'])
           print("student retype_password:",form.cleaned_data['retype_password'])
           print("student age:",form.cleaned_data['age'])
       else:
            print("please enter the details correctly")
    else:
      form = StudentForm
    return render(request,'student_form.html',{'form':form})