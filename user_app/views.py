from django.shortcuts import render
from mediplus . models import userdetails

# Create your views here.
def userprofile(request):
    user_id=request.session['uid']
    data=userdetails.objects.get(pk=user_id)
    return render(request,'userprofile.html',{'result':data})
