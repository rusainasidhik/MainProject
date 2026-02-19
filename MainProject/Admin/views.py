from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
from Agency.models import *
from User.models import *

# Create your views here.
def HomePage(request):
    if 'aid' in request.session:
        return render(request,'Admin/HomePage.html')
    else:
        return redirect("Guest:Login")
def Adminregistration(request):
    if 'aid' in request.session:
        data=tbl_adminregistration.objects.all()
        if request.method=="POST":
            name=request.POST.get("txt_name")
            email=request.POST.get("txt_email")
            password=request.POST.get("txt_password")
            checkemail = tbl_adminregistration.objects.filter(admin_email=email).count()
            if checkemail > 0:
                return render(request,'Guest/AdminRegistration.html',{'msg':"Email Already Existing"})
            else:
                tbl_adminregistration.objects.create(admin_name=name,admin_email=email,admin_password=password)
                return render(request,'Admin/AdminRegistration.html',{'msg':'data inserted'})  
        else:
            return render(request,'Admin/AdminRegistration.html',{"adminregistration":data})  
    else:
        return redirect("Guest:Login")  

def deladmin(request,id):
    if 'aid' in request.session:
        tbl_adminregistration.objects.get(id=id).delete()
        return redirect("Admin:Adminregistration")
    else:
        return redirect("Guest:Login")
def editadmin(request,id):
    if 'aid' in request.session:
        editdata=tbl_adminregistration.objects.get(id=id)
        if request.method=="POST":
            name=request.POST.get("txt_name")
            email=request.POST.get("txt_email")
            editdata.admin_name=name
            editdata.admin_email=email
            editdata.save()
            return redirect("Admin:Adminregistration")
        else:
            return render(request,'Admin/AdminRegistration.html',{'editdata':editdata})
    else:
        return redirect("Guest:Login")


def District(request):
    country = tbl_country.objects.all()
    district = tbl_district.objects.all()

    if request.method == "POST":
        dist = request.POST.get("txt_district")
        state_id = request.POST.get("sel_state")
        state = tbl_state.objects.get(id=state_id)
        tbl_district.objects.create(
            district_name=dist,
            state=state
        )
        return redirect("Admin:District")

    return render(request, 'Admin/District.html', {
        'countrydata': country,
        'district': district
    })


def editdistrict(request, id):
    editdata = tbl_district.objects.get(id=id)
    country = tbl_country.objects.all()
    district = tbl_district.objects.all()

    if request.method == "POST":
        editdata.district_name = request.POST.get("txt_district")
        state_id = request.POST.get("sel_state")
        editdata.state = tbl_state.objects.get(id=state_id)
        editdata.save()
        return redirect("Admin:District")

    return render(request, 'Admin/District.html', {
        'countrydata': country,
        'district': district,
        'editdata': editdata
    })


def deldistrict(request, id):
    tbl_district.objects.get(id=id).delete()
    return redirect("Admin:District")
        
def Category(request):
    if 'aid' in request.session:
        data=tbl_category.objects.all()
        if request.method=="POST":
            category=request.POST.get("txt_category")
            photo=request.FILES.get('file_photo')
            checkcategory = tbl_category.objects.filter(category_name=category).count()
            if checkcategory > 0:
                return render(request,'Admin/Category.html',{'msg':"Category Already Existing"})
            else:
                tbl_category.objects.create(category_name=category,category_photo=photo)
                return render(request,'Admin/Category.html',{'msg':'data inserted'})
        else:
            return render(request,'Admin/Category.html',{"category":data})
    else:
        return redirect("Guest:Login")  
def delcategory(request,id):
    if 'aid' in request.session:
        tbl_category.objects.get(id=id).delete()
        return redirect("Admin:Category")
    else:
        return redirect("Guest:Login")
def editcategory(request,id):
    if 'aid' in request.session:
        editdata=tbl_category.objects.get(id=id)
        if request.method=="POST":
            category=request.POST.get("txt_category")
            editdata.category_name=category
            editdata.save()
            return redirect("Admin:Category")
        else:
            return render(request,'Admin/Category.html',{'editdata':editdata})
    else:
        return redirect("Guest:Login")
def place(request):   
    if 'aid' in request.session:
        place=tbl_place.objects.all()    
        data=tbl_country.objects.all()
        if request.method=="POST":
            district=tbl_district.objects.get(id=request.POST.get('sel_district'))
            place=request.POST.get("txt_place")
            tbl_place.objects.create(place_name=place,district=district)
            return render(request,'Admin/Place.html',{'msg':'data inserted'})
        else:
            return render(request,'Admin/place.html',{'countrydata':data,'placedata':place})
    else:
        return redirect("Guest:Login")  
def delplace(request,did):
    if 'aid' in request.session:
        tbl_place.objects.get(id=did).delete()
        return redirect("Admin:Place")
    else:
        return redirect("Guest:Login")
def editplace(request,eid):
    if 'aid' in request.session:
        country=tbl_country.objects.all()
        editdata=tbl_place.objects.get(id=eid)
        if request.method=="POST":
            place=request.POST.get("txt_place")
            editdata.place_name=place
            district=tbl_district.objects.get(id=request.POST.get('sel_district'))
            editdata.district=district
            editdata.save()
            return redirect("Admin:Place")
        else:
            return render(request,'Admin/Place.html',{'editdata':editdata,'countrydata':country})
    else:
        return redirect("Guest:Login")
def subcategory(request):    
    subcategory=tbl_subcategory.objects.all()
    data=tbl_category.objects.all()    
    if request.method=="POST":
        category=tbl_category.objects.get(id=request.POST.get('txt_category'))
        subcategory=request.POST.get("txt_subcategory")
        tbl_subcategory.objects.create(subcategory_name=subcategory,category=category)
        return render(request,'Admin/SubCategory.html',{'msg':'data inserted'})
    else:
        return render(request,'Admin/SubCategory.html',{'categorydata':data,'subcategorydata':subcategory})
def delsub(request,did):
    tbl_subcategory.objects.get(id=did).delete()
    return redirect("Admin:Subcategory")
def editsub(request,eid):
    category=tbl_category.objects.all()
    editdata=tbl_subcategory.objects.get(id=eid)
    if request.method=="POST":
        subcategory=request.POST.get("txt_subcategory")
        editdata.subcategory_name=subcategory
        category=tbl_category.objects.get(id=request.POST.get('txt_category'))
        editdata.category=category
        editdata.save()
        return redirect("Admin:Subcategory")
    else:
        return render(request,'Admin/SubCategory.html',{'editdata':editdata,'categorydata':category})
def UserList(request):
    if 'aid' in request.session:
        userdata=tbl_userreg.objects.all()
        return render(request,'Admin/UserList.html',{'user':userdata})
    else:
        return redirect("Guest:Login")
def product(request):
    if 'aid' in request.session:
        product=tbl_product.objects.all()
        category= tbl_category.objects.all()
        if request.method=="POST":
            name=request.POST.get('txt_name')
            details=request.POST.get('txt_details')
            photo=request.FILES.get('file_photo')
            price=request.POST.get('num_price')
            brand=request.POST.get('txt_brand')
            categoryid=tbl_category.objects.get(id=request.POST.get('txt_category'))
            tbl_product.objects.create(product_name=name,product_details=details,product_photo=photo,product_price=price,product_brand=brand,category=categoryid)
            return render(request,'Admin/Product.html',{'msg':'data inserted'})
        else:
            return render(request,'Admin/Product.html',{'categorydata':category,'productdata':product})
    else:
        return redirect("Guest:Login")  
def delproduct(request,id):
    if 'aid' in request.session:
        tbl_product.objects.get(id=id).delete()
        return redirect("Admin:product")
    else:
        return redirect("Guest:Login")
def editproduct(request,id):
    if 'aid' in request.session:
        productdata=tbl_product.objects.get(id=id)
        category= tbl_category.objects.all()
        if request.method=="POST":
            name=request.POST.get("txt_name")
            details=request.POST.get("txt_details")
            price=request.POST.get("num_price")
            photo = request.FILES.get("file_photo")
            categoryid=tbl_category.objects.get(id=request.POST.get('txt_category'))
            if photo :
                productdata.product_photo=photo
            productdata.product_name=name
            productdata.product_details=details
            productdata.product_price=price
            productdata.category == categoryid
            productdata.save()
            return redirect("Admin:product")
        else:
            return render(request,'Admin/Product.html',{'editdata':productdata,'categorydata':category})
    else:
        return redirect("Guest:Login")
def Addgallery(request,id):
    if 'aid' in request.session:
        gallery=tbl_gallery.objects.filter(product=id)
        productid= tbl_product.objects.get(id=id)
        if request.method=="POST":
            file=request.FILES.get("file_photo")
            
            tbl_gallery.objects.create(gallery_file=file,product=productid)
            return render(request,'Admin/Addgallery.html',{'msg':'data inserted'})
        else:
            return render(request,'Admin/Addgallery.html',{'productdata':product,'gallerydata':gallery})
    else:
        return redirect("Guest:Login")  
def delgallery(request,id):
    if 'aid' in request.session:
        tbl_gallery.objects.get(id=id).delete()
        return redirect("Admin:product")
    else:
        return redirect("Guest:Login")
def Agencyverification(request):
    if 'aid' in request.session:
        data=tbl_agency.objects.all()
        return render(request,'Admin/Agencyverification.html',{'agency':data})
    else:
        return redirect("Guest:Login")  
def State(request):
    if 'aid' in request.session:
        statedata=tbl_state.objects.all()
        countrydata=tbl_country.objects.all()
        if request.method=="POST":
            country=tbl_country.objects.get(id=request.POST.get('txt_country'))
            state=request.POST.get("txt_state")
            checkstate = tbl_state.objects.filter(state_name=state).count()
            if checkstate > 0:
                return render(request,'Admin/State.html',{'msg':"State Already Existing"})
            else:
                tbl_state.objects.create(state_name=state,country=country)
                return render(request,'Admin/State.html',{'msg':'data inserted'})   
        else:
            return render(request,'Admin/State.html',{"statedata":statedata,'countrydata':countrydata})
    else:
        return redirect("Guest:Login")  


def delstate(request,id):
    if 'aid' in request.session:
        tbl_state.objects.get(id=id).delete()
        return redirect("Admin:State")
    else:
        return redirect("Guest:Login")
def editstate(request,id):
    if 'aid' in request.session:
        editdata=tbl_state.objects.get(id=id)
        if request.method=="POST":
            state=request.POST.get("txt_state")
            editdata.state_name=state
            editdata.save()
            return redirect("Admin:State")
        else:
            return render(request,'Admin/State.html',{"editdata":editdata})
    else:
        return redirect("Guest:Login")
def location(request):
    if 'aid' in request.session:
        data=tbl_location.objects.all()
        countrydata=tbl_country.objects.all()
        if request.method=="POST":
            country=tbl_country.objects.get(id=request.POST.get('sel_country'))
            name=request.POST.get('txt_name')
            details=request.POST.get('txt_details')
            photo=request.FILES.get('file_photo')
            placeid=tbl_place.objects.get(id=request.POST.get('sel_place'))
            checklocation = tbl_location.objects.filter(location_name=name).count()
            if checklocation > 0:
                return render(request,'Admin/Location.html',{'msg':"Location Already Existing"})
            else:
                tbl_location.objects.create(location_name=name,location_details=details,location_photo=photo,place=placeid)
                return render(request,'Admin/Location.html',{'msg':'data inserted'})   
        else:
            return render(request,'Admin/Location.html',{'countrydata':countrydata,'location':data})
    else:
        return redirect("Guest:Login")  
def editlocation(request,id):
        editdata=tbl_location.objects.get(id=id)
        if request.method=="POST":
            name=request.POST.get("txt_name")
            details=request.POST.get("txt_details")
            Photo=request.FILES.get("file_photo")
            editdata.location_name=name
            editdata.location_details=details
            editdata.location_photo=Photo
            editdata.save()
            return redirect("Admin:Location")
        else:
            return render(request,'Admin/Location.html',{"editdata":editdata})
def ajaxdistrict(request):
    data= tbl_district.objects.filter(state=request.GET.get("did"))
    return render(request,"Admin/AjaxDistrict.html",{'data':data})

def ajaxplace(request):
    data= tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,"Admin/AjaxPlace.html",{'data':data})

def dellocation(request,id):
    if 'aid' in request.session:

        tbl_location.objects.get(id=id).delete()
        return redirect("Admin:Location")
    else:
        return redirect("Guest:Login")
def Gallery(request,id):
    if 'aid' in request.session:
        gallery=tbl_gallery.objects.filter(location=id)
        location= tbl_location.objects.all()
        if request.method=="POST":
            file=request.FILES.get("file_photo")
            locationid=tbl_location.objects.get(id=id)
            tbl_gallery.objects.create(gallery_file=file,location=locationid)
            return render(request,'Admin/Addgallery.html',{'msg1':'data inserted'})
        else:
            return render(request,'Admin/Addgallery.html',{'productdata':location,'gallerydata':gallery})
    else:
        return redirect("Guest:Login")  

def dellocationgallery(request,id):
    if 'aid' in request.session:
        tbl_gallery.objects.get(id=id).delete()
        return redirect("Admin:Location")
    else:
        return redirect("Guest:Login")
def Stock(request,id):
    if 'aid' in request.session:
        stockdata= tbl_stock.objects.all()
        if request.method=="POST":
            stock=request.POST.get('txt_stock')
            productid=tbl_product.objects.get(id=id)
            tbl_stock.objects.create(stock_count=stock,product=productid)
            return render(request,'Admin/AddStock.html',{'msg':'data inserted'})
        else:
            return render(request,'Admin/AddStock.html',{'stock':stockdata}) 
    else:
        return redirect("Guest:Login")  
def ViewLocationRequest(request):
    if 'aid' in request.session:
        requestdata=tbl_locationrequest.objects.all()
        return render(request,'Admin/ViewLocationRequest.html',{'locationrequest':requestdata})  
    else:
        return redirect("Guest:Login")
def acceptrequest(request,aid):
    if 'aid' in request.session: 
        locationreq=tbl_locationrequest.objects.get(id=aid)
        locationreq.locationrequest_status=1
        locationreq.save()
        return redirect("Admin:ViewLocationRequest")
    else:
        return redirect("Guest:Login")
def rejectrequest(request,rid):
    if 'aid' in request.session:
        locationreq=tbl_locationrequest.objects.get(id=rid)
        locationreq.locationrequest_status=2
        locationreq.save()
        return redirect("Admin:ViewLocationRequest")
    else:
        return redirect("Guest:Login")
def acceptrequest(request,aid):
    if 'aid' in request.session:
        agencyreq=tbl_agency.objects.get(id=aid)
        agencyreq.agency_status=1
        agencyreq.save()
        return redirect("Admin:Agencyverification")
    else:
        return redirect("Guest:Login")
def rejectrequest(request,rid):
    if 'aid' in request.session:
        agencyreq=tbl_agency.objects.get(id=rid)
        agencyreq.agency_status=2
        agencyreq.save()
        return redirect("Admin:Agencyverification")
    else:
        return redirect("Guest:Login")
def Country(request):
        countrydata=tbl_country.objects.all()
        if request.method=="POST":
            country=request.POST.get("txt_country")
            checkcountry = tbl_country.objects.filter(country_name=country).count()
            if checkcountry > 0:
                return render(request,'Admin/Country.html',{'msg':"Country Already Existing"})
            else:
                tbl_country.objects.create(country_name=country)
                return render(request,'Admin/Country.html',{'msg':'data inserted'})   
        else:
            return render(request,'Admin/Country.html',{"countrydata":countrydata})
def delcountry(request,id):
        tbl_country.objects.get(id=id).delete()
        return redirect("Admin:Country")
def editcountry(request,id):
        editdata=tbl_country.objects.get(id=id)
        if request.method=="POST":
            country=request.POST.get("txt_country")
            editdata.country_name=country
            editdata.save()
            return redirect("Admin:Country")
        else:
            return render(request,'Admin/Country.html',{"editdata":editdata})  


def ajaxstate(request):
    cid = request.GET.get("cid")
    states = tbl_state.objects.filter(country_id=cid)
    return render(request, "Admin/ajaxstate.html", {"states": states})


def ViewBookings(request):
    bookings = tbl_booking.objects.all()
    return render(request, 'Admin/ViewBooking.html', {'bookings': bookings})

def orderpack(request,id):
    pack=tbl_cart.objects.get(id=id)
    pack.cart_status=3
    pack.save()
    return redirect("Admin:ViewBookings")

def ordership(request,id):
    ship=tbl_cart.objects.get(id=id)
    ship.cart_status=4
    ship.save()
    return redirect("Admin:ViewBookings")

def orderfordelivery(request,id):
    fordelivery=tbl_cart.objects.get(id=id)
    fordelivery.cart_status=5
    fordelivery.save()
    return redirect("Admin:ViewBookings")

def delivery(request,id):
    delivery=tbl_cart.objects.get(id=id)
    delivery.cart_status=6
    delivery.save()
    return redirect("Admin:ViewBookings")

