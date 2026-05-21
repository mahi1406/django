"""
URL configuration for djangoproject915am project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

import sessionapp

urlpatterns = [
    path("admin/", admin.site.urls),
    path('myapp',include('myapp.urls')),
    path('static/',include('staticfilesapp.urls')),
    path('dtl',include('dtlapp.urls')),
    path('dtl1/',include('dtlapp1.urls')),
    path('modelapp/',include('modelapp.urls')),
    path('djforms',include('djangoformsapp.urls')),
    path('djforms1',include('djangoformsapp1.urls')),
    path('dyanamic',include('dyanamicurlapp.urls')),
    path('cookieapp/',include('cookieapp.urls')),
    path('session/',include('sessionapp.urls')),
    path('session/',include('sessionapp1.urls')),
    path('sessionapp1/',include('sessionapp2.urls')),
    path('cacheapp',include('cacheapp.urls')),
    path('',include('authenticationapp.urls')),


]
