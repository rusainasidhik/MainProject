from django.db import models
from Admin.models import *
# Create your models here.
class tbl_userreg(models.Model):
    user_name=models.CharField(max_length=50)
    user_email=models.CharField(max_length=50)
    user_contact=models.CharField(max_length=50)
    user_address=models.CharField(max_length=50)
    user_password=models.CharField(max_length=50)
    user_photo=models.FileField(upload_to='Assets/UserDocs/')
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    
class tbl_agency(models.Model):
    agency_name=models.CharField(max_length=50)
    agency_email=models.CharField(max_length=50)
    agency_contact=models.CharField(max_length=50)
    agency_address=models.CharField(max_length=50)
    agency_logo=models.FileField(upload_to='Assets/UserDocs/')
    agency_license=models.FileField(upload_to='Assets/UserDocs/')
    agency_password=models.CharField(max_length=50)
    agency_status=models.IntegerField(default=0)
    agency_doj=models.DateField(auto_now_add=True,null=True)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

