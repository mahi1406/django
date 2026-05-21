from django import forms 
from djangoformsapp1.models import Manager

# class ManagerForms(forms.Form):
#     name = forms.CharField(max_length = 20,widget=forms.TextInput(attrs={'class':'form-control'}))
#     address = forms.CharField(max_length=20,widget=forms.TextInput(attrs={'class':'form-control'}))
#     mail = forms.EmailField( max_length=30,widget=forms.TextInput(attrs={'class':'form-control'}))
#     age = forms.IntegerField(widget=forms.TextInput(attrs={'class':'form-control'}))
    

class ManagerForms(forms.ModelForm):
    class Meta:
        model = Manager
        fields = '__all__'
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'address':forms.TextInput(attrs={'class':'form-control'}),
            'mail':forms.TextInput(attrs={'class':'form-control'}),
            'age':forms.TextInput(attrs={'class':'form-control'}),

        }
  
