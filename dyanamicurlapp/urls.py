from django.urls import path
from dyanamicurlapp import views

urlpatterns = [
    path('',views.my_home,name="home"),
    path('employee/<int:emp_id>',views.emp_details,name="details"),
]
