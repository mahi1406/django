from django.urls import path
from djangoformsapp import views

urlpatterns = [
    path('',views.student_view),
]
