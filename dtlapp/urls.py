from django.urls import path
from dtlapp import views

urlpatterns = [
    path('',views.my_view)
]