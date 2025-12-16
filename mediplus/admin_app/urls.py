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
    path('user_view',views.user_view),
    path('contact',views.contact),
    path('admin_appoinment_view',views.admin_appoinment_view),
    path('user_delete/<int:id>',views.user_delete,name="user_delete"),
    path('user_update/<int:id>',views.user_update,name="user_update"),
    path('user_update/user_data_update/<int:id>',views.user_update,name="user_data_update"),
    path('doctor_details',views.doctor_details),
    path('doctor_view', views.doctor_view),
    path('doctor_delete/<int:id>', views.doctor_delete, name="doctor_delete"),
    path('doctor_update/<int:id>', views.doctor_update, name="doctor_update"),
    path('doctor_update/doctor_data_updates/<int:id>', views.doctor_data_updates, name="doctor_data_updates"),
 
]+static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
