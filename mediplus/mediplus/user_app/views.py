from django.shortcuts import render,redirect
from mediplus . models import userdetails
from .models import appoinment_details
from admin_app.models import doctordetails

# Create your views here.
def userprofile(request):
    user_id=request.session['uid']
    data=userdetails.objects.get(pk=user_id)
    return render(request,'userprofile.html',{'result':data})

def user_appoinment(request):
     docdata=doctordetails.objects.all()
     user_id=request.session['uid']
     if request.method=="POST":
          patientname=request.POST.get('patientname')
          patientemail=request.POST.get('patientemail')
          patientphone=request.POST.get('patientphone')
          patientdoctor=request.POST.get('patientdoctor')
          data=appoinment_details(user_id=user_id,patientname=patientname,patientemail=patientemail,patientphone=patientphone,patientdoctor=patientdoctor)
          data.save()
          return redirect (user_appoinment_view)
     return render(request,'user_appoinment.html',{'result':docdata})

def user_appoinment_view(request):
     user_id=request.session['uid']
     data=appoinment_details.objects.filter(user_id=user_id)
     return render(request,'user_appoinment_view.html',{'result':data})
def appoinment_delete(request,id):
    data=appoinment_details.objects.get(pk=id)
    data.delete()
    return redirect(user_appoinment_view)
def appoinment_update(request,id):
     docdata=doctordetails.objects.all()
     data=appoinment_details.objects.get(pk=id)
     return render(request,'appoinment_update.html',{'result':data,'docdata':docdata})

def appoinment_updates(request,id):
     user_id=request.session['uid']
     if request.method=="POST":
          patientname=request.POST.get('patientname')
          patientemail=request.POST.get('patientemail')
          patientphone=request.POST.get('patientphone')
          patientdoctor=request.POST.get('patientdoctor')
          data=appoinment_details(id=id,user_id=user_id,patientname=patientname,patientemail=patientemail,patientphone=patientphone,patientdoctor=patientdoctor)
          data.save()
          return redirect (user_appoinment_view)
     return render(request,'appoinment_update.html')
