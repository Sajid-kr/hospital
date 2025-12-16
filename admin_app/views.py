from django.shortcuts import render,redirect
from mediplus.models import userdetails

# Create your views here.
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