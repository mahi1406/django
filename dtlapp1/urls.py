from django.urls import path
from dtlapp1 import views

urlpatterns = [
    path('v1/',views.my_view),
    path('',views.dt_view),
]