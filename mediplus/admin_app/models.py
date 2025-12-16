from django.db import models

# Create your models here.

class doctordetails(models.Model):
    doctor_photo=models.ImageField()
    doctor_name=models.CharField(max_length=200)
    doctor_email=models.CharField(max_length=200)
    doctor_phone=models.CharField(max_length=200)
    doctor_payment=models.CharField(max_length=200)
    doctor_hour=models.CharField(max_length=200)
    doctor_specialisation=models.CharField(max_length=200)

class contactdetails(models.Model):
    name=models.CharField(max_length=200)
    email=models.CharField(max_length=200)
    phone=models.CharField(max_length=200)
    subject=models.CharField(max_length=200)
    message=models.CharField(max_length=200)