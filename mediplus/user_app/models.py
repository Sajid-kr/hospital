from django.db import models

# Create your models here.

class appoinment_details(models.Model):
    user_id=models.CharField(max_length=12)
    patientname=models.CharField(max_length=200)
    patientemail=models.CharField(max_length=200)
    patientphone=models.CharField(max_length=200)
    patientdoctor=models.CharField(max_length=200)