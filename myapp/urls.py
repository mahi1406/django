from django.urls import path
from myapp import views

urlpatterns = [
    path('',views.home),
    path('add/',views.add),
]
