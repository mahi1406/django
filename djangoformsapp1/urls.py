from django.urls import path
from djangoformsapp1 import views

urlpatterns = [
    path('',views.manager_view),
    path('get/',views.get_manager_details),
]

