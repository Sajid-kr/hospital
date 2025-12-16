from django.shortcuts import render,redirect
from . models import *
# Create your views here.
def index(request):
    return render(request,'index.html')
def contact(request):
    return render(request,'contact.html')
def services(request):
    return render(request,'services.html')
def register(request):
    if request.method=="POST":
        userphoto=request.FILES["userphoto"]
        username=request.POST.get('username')
        useremail=request.POST.get('useremail')
        userphone=request.POST.get('userphone')
        userpassword=request.POST.get('userpassword')
        data=userdetails(userphoto=userphoto,username=username,useremail=useremail,userphone=userphone,userpassword=userpassword)
        data.save()
        return redirect(login)
    return render(request,'register.html')
def login(request):
    useremail = request.POST.get('useremail')
    userpassword = request.POST.get('userpassword')

    if useremail == 'admin@gmail.com' and userpassword =='admin':
        request.session['email'] = useremail
        request.session['admin'] ='admin'
        return render(request,'index.html',{'status': 'admin login success'})

    elif userdetails.objects.filter(useremail=useremail,userpassword=userpassword).exists():
        data=userdetails.objects.get(useremail=request.POST['useremail'],userpassword=userpassword)
        if data.userpassword == request.POST['userpassword']:
            request.session['uid'] = data.id
            request.session['uname'] = data.username
            request.session['uemail'] = useremail
            request.session['user'] = 'user'
            return render(request,'index.html', {'status': 'user login success'})

    else:
            return render(request, 'login.html', {'status': 'login failed'})
def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(index)

def doctor_details(request):
    if request.method=="POST":
        doctor_photo=request.FILES["doctor_photo"]
        doctor_name=request.POST.get('doctor_name')
        doctor_email=request.POST.get('doctor_email')
        doctor_phone=request.POST.get('doctor_phone')
        doctor_payment=request.POST.get('doctor_payment')
        doctor_hour=request.POST.get('doctor_hour')
        doctor_specialisation=request.POST.get('doctor_specialisation')
        data=doctor_details(doctor_photo=doctor_photo,doctor_name= doctor_name,doctor_email=doctor_email,doctor_phone=doctor_phone,doctor_payment=doctor_payment,doctor_specialisation=doctor_specialisation)
        data.save()
        #return redirect(login)
    return render(request,'doctor_details.html')