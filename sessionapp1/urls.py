from django.urls import path
from sessionapp1 import views

urlpatterns = [
    path('set/',views.setsession),
    path('check/',views.checksession),
    path('del/',views.deletesession)
]
