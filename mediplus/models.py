from django.db import models

# Create your models here.
class userdetails(models.Model):
    userphoto=models.ImageField()
    username=models.CharField(max_length=200)
    useremail=models.CharField(max_length=200)
    userphone=models.CharField(max_length=200)
    userpassword=models.CharField(max_length=200)

class doctor_details(models.Model):
    doctor_photo=models.ImageField()
    doctor_name=models.CharField(max_length=200)
    doctor_email=models.CharField(max_length=200)
    doctor_phone=models.CharField(max_length=200)
    doctor_payment=models.CharField(max_length=200)
    doctor_hour=models.CharField(max_length=200)
    doctor_specialisation=models.CharField(max_length=200)
