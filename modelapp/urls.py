from django.urls import path
from modelapp import views

urlpatterns = [
    path('',views.get_emp_data),
]
