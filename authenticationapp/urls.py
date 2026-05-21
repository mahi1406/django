from django.urls import path
from authenticationapp import views

urlpatterns = [
    path('',views.Sign_Up,name="signup"),
    path('login/',views.user_login,name="login"),
    path('profile/',views.profile,name="profile"),
    path('logout/',views.user_logout,name="logout"),
    path('changepassword/',views.user_changepassword,name="changepassword"),
    path('changepassword1/',views.user_changepassword1,name="changepassword1"),
]



