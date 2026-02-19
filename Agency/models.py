from django.db import models
from Guest.models import *
from Admin.models import *
from Agency.models import *


# Create your models here.
class tbl_packagehead(models.Model):
    package_name=models.CharField(max_length=50)
    package_details=models.CharField(max_length=50)
    package_amount=models.CharField(max_length=50)
    package_file=models.FileField(upload_to='Assets/UserDocs/')
    agency=models.ForeignKey(tbl_agency,on_delete=models.CASCADE)

class tbl_packagebody(models.Model):
    packagebody_details=models.CharField(max_length=50)
    location=models.ForeignKey(tbl_location,on_delete=models.CASCADE)
    package=models.ForeignKey(tbl_packagehead,on_delete=models.CASCADE)

class tbl_locationrequest(models.Model):
    locationrequest_photo=models.FileField(upload_to='Assets/LocationDocs/')
    locationrequest_details=models.CharField(max_length=50)
    locationrequest_status=models.IntegerField(default=0)
    agency=models.ForeignKey(tbl_agency,on_delete=models.CASCADE)
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

class tbl_offer(models.Model):
    offer_fromdate=models.DateField()
    offer_todate=models.DateField()
    offer_percentage=models.CharField(max_length=50)
    package=models.ForeignKey(tbl_packagehead,on_delete=models.CASCADE)
