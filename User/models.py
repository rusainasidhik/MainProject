from django.db import models
from Guest.models import *
from Agency.models import *

# # Create your models here.
class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=50)
    complaint_description=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_userreg,on_delete=models.CASCADE)

class tbl_customrequest(models.Model):
    customrequest_details=models.CharField(max_length=50)
    customrequest_date=models.DateField(auto_now_add=True)
    customrequest_todate=models.DateField()
    customrequest_status=models.IntegerField(default=0)
    customrequest_amount=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_userreg,on_delete=models.CASCADE)
    agency=models.ForeignKey(tbl_agency,on_delete=models.CASCADE)

class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_status=models.IntegerField(default=0)
    booking_amount=models.CharField(max_length=40,null=True)
    user=models.ForeignKey(tbl_userreg,on_delete=models.CASCADE)
    
class tbl_cart(models.Model):
    cart_quantity=models.IntegerField(default=1)
    cart_status=models.IntegerField(default=0)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)
    booking=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)

class tbl_packagerequest(models.Model):
    packagerequest_details=models.CharField(max_length=50)
    packagerequest_date=models.DateField(auto_now_add=True)
    packagerequest_todate=models.DateField()
    packagerequest_status=models.IntegerField(default=0)
    packagerequest_amount=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_userreg,on_delete=models.CASCADE)
    package=models.ForeignKey(tbl_packagehead,on_delete=models.CASCADE) 
class tbl_rating(models.Model):
    rating_data=models.IntegerField()
    user=models.ForeignKey(tbl_userreg,on_delete=models.CASCADE)
    user_review=models.CharField(max_length=500)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)
    datetime=models.DateTimeField(auto_now_add=True)
class tbl_chat(models.Model):
    chat_content = models.CharField(max_length=500)
    chat_time = models.DateTimeField()
    chat_file = models.FileField(upload_to='ChatFiles/')
    user_from = models.ForeignKey(tbl_userreg,on_delete=models.CASCADE,related_name="user_from",null=True)
    user_to = models.ForeignKey(tbl_userreg,on_delete=models.CASCADE,related_name="user_to",null=True)
    agency_to = models.ForeignKey(tbl_agency,on_delete=models.CASCADE,related_name="agency_to",null=True)
    agency_from = models.ForeignKey(tbl_agency,on_delete=models.CASCADE,related_name="agency_from",null=True)