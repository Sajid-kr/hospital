"""
URL configuration for mediplus project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('userprofile',views.userprofile),
    path('user_appoinment',views.user_appoinment),
    path('user_appoinment_view',views.user_appoinment_view),
    path('appoinment_delete/<int:id>',views.appoinment_delete,name="appoinment_delete"),
    path('appoinment_update/<int:id>',views.appoinment_update,name="appoinment_update"),
    path('appoinment_update/appoinment_updates/<int:id>',views.appoinment_updates,name="appoinment_updates"),



 
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
