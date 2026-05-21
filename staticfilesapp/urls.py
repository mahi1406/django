from django.urls import path
from staticfilesapp import views

urlpatterns = [
    path('',views.my_view),
]