from django.shortcuts import render,redirect
from mediplus.models import userdetails
from . models import *
from user_app.models import appoinment_details
# Create your views here.

def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        data=contactdetails(name=name,email=email,phone=phone,subject=subject,message=message)
        data.save()
    return render(request,'contact.html')
def user_view(request):
    data=userdetails.objects.all()
    return render(request,'user_view.html',{'response':data})
def user_delete(request,id):
    data=userdetails.objects.get(pk=id)
    data.delete()
    return redirect(user_view)
def user_update(request,id):
    data=userdetails.objects.get(pk=id)
    return render(request,'user_update.html',{'response':data})
def user_data_updates(request,id):
     if request.method=="POST":
        userphoto=request.FILES["userphoto"]
        username=request.POST.get('username')
        useremail=request.POST.get('useremail')
        userphone=request.POST.get('userphone')
        userpassword=request.POST.get('userpassword')
        data=userdetails(id=id,userphoto=userphoto,username=username,useremail=useremail,userphone=userphone,userpassword=userpassword)
        data.save()
        return redirect(user_view)
     return render(request,'user_update.html')

def doctor_details(request):
    if request.method=="POST":
        doctor_photo=request.FILES["doctor_photo"]
        doctor_name=request.POST.get('doctor_name')
        doctor_email=request.POST.get('doctor_email')
        doctor_phone=request.POST.get('doctor_phone')
        doctor_payment=request.POST.get('doctor_payment')
        doctor_hour=request.POST.get('doctor_hour')
        doctor_specialisation=request.POST.get('doctor_specialisation')
        data=doctordetails(doctor_photo=doctor_photo,doctor_name= doctor_name,doctor_email=doctor_email,doctor_phone=doctor_phone,doctor_payment=doctor_payment,doctor_specialisation=doctor_specialisation)
        data.save()
        #return redirect(login)
    return render(request,'doctor_details.html')

def doctor_view(request):
    data=doctordetails.objects.all()
    return render(request, 'doctor_view.html',{'response':data})

def doctor_delete(request,id):
    data=doctordetails.objects.get(pk=id)
    data.delete()
    return redirect(doctor_view)

def doctor_update(request,id):
    data=doctordetails.objects.get(pk=id)
    return render(request, 'doctor_update.html',{'response':data})

def doctor_data_updates(request, id):
    if request.method=="POST":
        doctor_photo=request.FILES['doctor_photo'] #adding photo entering area in user details
        doctor_name=request.POST.get('doctor_name')
        doctor_email=request.POST.get('doctor_email')
        doctor_phone=request.POST.get('doctor_phone')
        doctor_payment=request.POST.get('doctor_payment')
        doctor_hour=request.POST.get('doctor_hour')
        doctor_specialisation=request.POST.get('doctor_specialisation')
        data=doctordetails(id=id, doctor_photo=doctor_photo, doctor_name=doctor_name, doctor_email=doctor_email, doctor_phone=doctor_phone, doctor_payment=doctor_payment, doctor_hour=doctor_hour, doctor_specialisation=doctor_specialisation)
        data.save()
        return redirect(doctor_view)
    return render(request, 'doctor_update.html')
def admin_appoinment_view(request):
     data=appoinment_details.objects.all()
     return render(request,'admin_appoinment_view.html',{'result':data})
