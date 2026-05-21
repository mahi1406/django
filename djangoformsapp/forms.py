from typing import Any
from django import forms
from django.core import validators

def start_with_s(name):
    if name[0]!='s':
        raise forms.ValidationError("the name  should starts with letter s")

class StudentForm(forms.Form):
    name = forms.CharField(validators=[start_with_s])
    address = forms.CharField(validators=[validators.MaxLengthValidator(10)])
    mail= forms.EmailField(max_length=30)
    age = forms.IntegerField()
    password= forms.CharField()
    retype_password=forms.CharField()
    age = forms.IntegerField()

    def clean(self) :
        super().clean()
        pwd = self.cleaned_data['password']
        rpwd = self.cleaned_data['retype_password']
        if pwd!= rpwd:
            raise forms.ValidationError("password mismatch")

    def clean_name(self) :
        name = self.cleaned_data['name']
        if len(name)<6:
            raise forms.ValidationError("name should be 6 char length")
        return name  
    def clean_age(self):
        age = self.cleaned_data['age']
        if (age)>100:
            raise forms.ValidationError("age should not exist 100")
        return age  

    
           
