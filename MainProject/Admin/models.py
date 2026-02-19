from django.db import models

# Create your models here.
class tbl_country(models.Model):
    country_name=models.CharField(max_length=50)

class tbl_state(models.Model): 
    state_name=models.CharField(max_length=50)
    country=models.ForeignKey(tbl_country,on_delete=models.CASCADE)

class tbl_district(models.Model):
    district_name=models.CharField(max_length=50)
    state=models.ForeignKey(tbl_state,on_delete=models.CASCADE)

class tbl_adminregistration(models.Model):
    admin_name=models.CharField(max_length=50)
    admin_email=models.CharField(max_length=50)
    admin_password=models.CharField(max_length=50)

class tbl_category(models.Model):
    category_name=models.CharField(max_length=50)
    category_photo=models.FileField(upload_to='Assets/UserDocs/',null=True)

class tbl_place(models.Model):
    place_name=models.CharField(max_length=50)
    district=models.ForeignKey(tbl_district,on_delete=models.CASCADE)

class tbl_subcategory(models.Model):
    subcategory_name=models.CharField(max_length=50)
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)

class tbl_product(models.Model):
    product_name=models.CharField(max_length=50)
    product_details=models.CharField(max_length=50)
    product_photo=models.FileField(upload_to='Assets/UserDocs/')
    product_price=models.CharField(max_length=50)
    product_brand=models.CharField(max_length=50,null=True)
    category=models.ForeignKey(tbl_category,on_delete=models.CASCADE)

class tbl_location(models.Model):
    location_name=models.CharField(max_length=50)
    location_details=models.CharField(max_length=50)
    location_photo=models.FileField(upload_to='Assets/UserDocs/')
    place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)

class tbl_gallery(models.Model):
    gallery_file=models.FileField(upload_to='Assets/UserDocs/')
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE,null=True)
    location=models.ForeignKey(tbl_location,on_delete=models.CASCADE,null=True)

class tbl_stock(models.Model):
    stock_count=models.CharField(max_length=50)
    stock_date=models.DateField(auto_now_add=True)
    product=models.ForeignKey(tbl_product,on_delete=models.CASCADE)