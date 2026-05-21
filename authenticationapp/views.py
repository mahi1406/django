from django.shortcuts import render
from authenticationapp.forms import SignUpForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm,SetPasswordForm
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.shortcuts import render, redirect
from django.http import HttpResponseRedirect
from .forms import EditUserProfileForm        


# Create your views here.
def Sign_Up(request):
    if request.method == 'POST':
        fm = UserCreationForm(request.POST)
        if fm.is_valid():          # ← check first!
            fm.save()
            return redirect('login')   # redirect after success
    else:
        fm = UserCreationForm()
    return render(request, 'signup.html', {'form': fm})
      

def user_login(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
           fm = AuthenticationForm(request=request,data=request.POST)
           if fm.is_valid():
               uname=fm.cleaned_data['username']
               pwd = fm.cleaned_data['password']
               user = authenticate(username=uname,password=pwd)
               if user is not None:
                  login(request,user)
                  return HttpResponseRedirect('/profile/') 
           else:
            messages.info(request,"please check the details correctely")        
        else:
           fm = AuthenticationForm()
        return render(request,'login.html',{'form':fm})  
    else:
        return HttpResponseRedirect('/profile/')   
       
def profile(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            fm = EditUserProfileForm(request.POST, instance=request.user)
            if fm.is_valid():
                fm.save()
                messages.success(request,"user update sucessully")
        return render(request,'profile.html',{'name':request.user})
    else:
        return HttpResponseRedirect('/login/')

def user_logout(request):
    logout(request)
    return HttpResponseRedirect('/login/')  

#change password with old password
def user_changepassword(request):
    if request.method == 'POST':
        fm = PasswordChangeForm (user=request.user,data=request.POST)
        if fm.is_valid():
            fm.save()
            update_session_auth_hash(request,fm.user)
            messages.success(request,"password has change sucessfully")
            return HttpResponseRedirect('/profile/')
    else:
        fm = PasswordChangeForm(user=request.user)
    return render(request,'changepassword.html',{'form':fm})
#  Hello

def user_changepassword1(request):     
    if request.method=='POST' :     
        fm=SetPasswordForm(user=request.user,data=request.POST)     
        if fm.is_valid():          
         fm.save() 
        update_session_auth_hash(request,fm.user)          
        messages.success(request,'Password changed successfully') 
        return HttpResponseRedirect('/profile/')     
    else:          
        fm=SetPasswordForm(user=request.user)    
        return render(request,'changepassword1.html',{'form':fm}) 
 
