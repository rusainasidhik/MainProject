from django.shortcuts import render,redirect
from User.models import*
from Guest.models import *
from Admin.models import *
from Agency.models import *
from django.db.models import Sum

# Create your views here.
def HomePage(request):
    if 'uid' in request.session:
        user = tbl_userreg.objects.get(id=request.session['uid'])
        return render(request,'User/HomePage.html')
    else:
        return redirect("Guest:Login")
def MyProfile(request):
    if 'uid' in request.session:
        user=tbl_userreg.objects.get(id=request.session['uid'])
        
        return render(request,'User/MyProfile.html',{'user':user})
    else:
        return redirect("Guest:Login")
def EditProfile(request):
    if 'uid' in request.session:
        userdata=tbl_userreg.objects.get(id=request.session['uid'])
        if request.method=="POST":
            name=request.POST.get('txt_name')
            email=request.POST.get('txt_email')
            contact=request.POST.get('num_contact')
            address=request.POST.get('txt_address')
            userdata.user_name=name
            userdata.user_email=email
            userdata.user_contact=contact
            userdata.user_address=address
            userdata.save()
            return redirect("User:MyProfile")
        else:
            return render(request,'User/EditProfile.html',{'userdata':userdata})
    else:
        return redirect("Guest:Login")
def ChangePassword(request):
    if 'uid' in request.session:
        user=tbl_userreg.objects.get(id=request.session['uid'])
        userpassword = user.user_password
        if request.method=="POST":
            old=request.POST.get('txt_old')
            new=request.POST.get('txt_new')
            confirm=request.POST.get('txt_confirm')
            if userpassword == old:
                if new == confirm:
                    user.user_password = new
                    user.save()
                    return redirect("User:MyProfile")
                else:
                    return render((request,'User/ChangePassword.html',{'msg':"Password Mismatch"}))
            else:
                return render((request,'User/ChangePassword.html',{'msg':"Password Incorrect"}))
        else:
            return render(request,'User/ChangePassword.html')
    else:
        return redirect("Guest:Login")
def Complaint(request):
    if 'uid' in request.session:
        user=tbl_userreg.objects.get(id=request.session['uid'])
        if request.method=="POST":
            title=request.POST.get('txt_title')
            description=request.POST.get('txt_description')
            tbl_complaint.objects.create(complaint_title=title,complaint_description=description,user=user)
            return render(request,'User/Complaint.html',{'msg':'data inserted'})
        else:
            return render(request,'User/Complaint.html')
    else:
        return redirect("Guest:Login")


def ViewProduct(request):
    if 'uid' in request.session:
        category = tbl_category.objects.all()
        return render(request, 'User/ViewProduct.html', {
            'categorys': category
        })
    else:
        return redirect("Guest:Login")


def CategoryProducts(request, id):
    category = tbl_category.objects.get(id=id)
    products = tbl_product.objects.filter(category=id)

    if request.method == "POST":

        if request.POST.get("txt_search"):
            products = products.filter(
                product_name__icontains=request.POST.get("txt_search")
            )
      

     

        sort = request.POST.get("sel_sort")
        if sort == "name_asc":
            products = products.order_by("product_name")
        elif sort == "name_desc":
            products = products.order_by("-product_name")
        elif sort == "price_low":
            products = products.order_by("product_price")
        elif sort == "price_high":
            products = products.order_by("-product_price")

    return render(request, 'User/CategoryProducts.html', {
        'category': category,
        'products': products
    })

def viewmore(request, id):
    product = tbl_product.objects.get(id=id)
    related_products = tbl_product.objects.filter(
        category=product.category
    ).exclude(id=id)

    return render(request, "User/ViewMore.html", {
        'product': product,
        'related_products': related_products
    })


def ViewAgency(request):
    if 'uid' in request.session:
        agencydata=tbl_agency.objects.all()
        return render(request,'User/ViewAgency.html',{'agency':agencydata}) 
    else:
        return redirect("Guest:Login")
def ViewPackage(request,id):
    if 'uid' in request.session:
        packagedata=tbl_packagehead.objects.filter(agency=id)
        return render(request,'User/ViewPackage.html',{'package':packagedata}) 
    else:
        return redirect("Guest:Login")
def ViewLocation(request):
    if 'uid' in request.session:
        locationdata=tbl_packagebody.objects.all()
        return render(request,'User/ViewLocation.html',{'location':locationdata})
    else:
        return redirect("Guest:Login") 
def CustomRequest(request,id):
    if 'uid' in request.session:
        agencyid=tbl_agency.objects.get(id=id)
        if request.method=="POST":
            todate=request.POST.get('txt_todate')
            details=request.POST.get('txt_details')
            userid=tbl_userreg.objects.get(id=request.session['uid'])
            tbl_customrequest.objects.create(customrequest_todate=todate,customrequest_details=details,user=userid,agency=agencyid)
            return render(request,'User/CustomRequest.html',{'msg':'data inserted'})
        else:
            return render(request,'User/CustomRequest.html')
    else:
        return redirect("Guest:Login")
def MyCustomRequest(request):
    if 'uid' in request.session:
        customdata=tbl_customrequest.objects.all()
        return render(request,'User/MyCustomRequest.html',{'request':customdata}) 
    else:
        return redirect("Guest:Login")
def delMyCustomRequest(request,id):
    if 'uid' in request.session:
        tbl_customrequest.objects.get(id=id).delete()
        return redirect("User:MyCustomRequest")
    else:
        return redirect("Guest:Login")


def AddCart(request,pid):
    productdata=tbl_product.objects.get(id=pid)
    userdata=tbl_userreg.objects.get(id=request.session["uid"])
    bookingcount=tbl_booking.objects.filter(user=userdata,booking_status=0).count()
    if bookingcount>0:
        bookingdata=tbl_booking.objects.get(user=userdata,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,product=productdata).count()
        if cartcount>0:
            msg="Already added"
            return render(request,"User/CategoryProducts.html",{'msg':msg,'id':productdata.category.id})
        else:
            tbl_cart.objects.create(booking=bookingdata,product=productdata)
            msg="Added To cart"
            return render(request,"User/CategoryProducts.html",{'msg':msg,'id':productdata.category.id})
    else:
        bookingdata = tbl_booking.objects.create(user=userdata)
        tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),product=productdata)
        msg="Added To cart"
        return render(request,"User/CategoryProducts.html",{'msg':msg,'id':productdata.category.id})\


def BuyNow(request,pid):
    productdata=tbl_product.objects.get(id=pid)
    userdata=tbl_userreg.objects.get(id=request.session["uid"])
    amount=productdata.product_price
    bookingdata = tbl_booking.objects.create(user=userdata,booking_amount=amount)
    request.session["bookingid"] = bookingdata.id
    tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),product=productdata)
    msg="Booking SuccessFull.."
    return redirect("User:Payment")

def MyCart(request):
    if request.method=="POST":
        bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
        bookingdata.booking_amount=request.POST.get("carttotalamt")
        bookingdata.booking_status=1
        bookingdata.save()
        cart = tbl_cart.objects.filter(booking=bookingdata)
        for i in cart:
            i.cart_status = 1
            i.save()
        return redirect("User:Payment")
    else:
        bookcount = tbl_booking.objects.filter(user=request.session["uid"],booking_status=0).count()
        if bookcount > 0:
            book = tbl_booking.objects.get(user=request.session["uid"],booking_status=0)
            request.session["bookingid"] = book.id
            cart = tbl_cart.objects.filter(booking=book)
            for i in cart:
                total_stock = tbl_stock.objects.filter(product=i.product.id).aggregate(total=Sum('stock_count'))['total']
                total_cart = tbl_cart.objects.filter(product=i.product.id, cart_status=1).aggregate(total=Sum('cart_quantity'))['total']
                # print(total_stock)
                # print(total_cart)
                if total_stock is None:
                    total_stock = 0
                if total_cart is None:
                    total_cart = 0
                total =  total_stock - total_cart
                i.total_stock = total
            return render(request,"User/MyCart.html",{'cartdata':cart})
        else:
            return render(request,"User/MyCart.html")
   
def DelCart(request,did):
   tbl_cart.objects.get(id=did).delete()
   return redirect("User:MyCart")

def CartQty(request):
   qty=request.GET.get('QTY')
   cartid=request.GET.get('ALT')
   cartdata=tbl_cart.objects.get(id=cartid)
   cartdata.cart_quantity=qty
   cartdata.save()
   return redirect("User:MyCart")


    

def Payment(request):
    bookingdata = tbl_booking.objects.get(id=request.session["bookingid"])
    amount = bookingdata.booking_amount

    if request.method == "POST":
        bookingdata.booking_status = 2
        bookingdata.save()

        cart = tbl_cart.objects.filter(booking=bookingdata)
        for i in cart:
            i.cart_status = 2
            i.save()

        return redirect("User:Loader")
    else:
            return render(request,"User/Payment.html",{'amount':amount})

def Loader(request):
    return render(request,"User/Loader.html")

def Payment_suc(request):
    return render(request,"User/Payment_suc.html")


def MyBooking(request):
    bookingdata = tbl_booking.objects.filter(user=request.session['uid'],booking_status__gte=0)
    return render(request,"User/MyBooking.html",{'bookingdata':bookingdata})

def cancel(request,id):
    cancel=tbl_cart.objects.get(id=id)
    cancel.cart_status=7
    cancel.save()
    return redirect("User:MyBooking")

def PackageRequest(request,id):
        packageid=tbl_packagehead.objects.get(id=id)
        if request.method=="POST":
            todate=request.POST.get('txt_todate')
            details=request.POST.get('txt_details')
            userid=tbl_userreg.objects.get(id=request.session['uid'])
            tbl_packagerequest.objects.create(packagerequest_todate=todate,packagerequest_details=details,user=userid,package=packageid)
            return render(request,'User/PackageBooking.html',{'msg':'data inserted','id':id})
        else:
            return render(request,'User/PackageBooking.html')

def MyPackageRequest(request):
    packagedata = tbl_packagerequest.objects.filter(user=request.session['uid']).order_by('-packagerequest_date')
    return render(request,'User/MyPackageBooking.html',{'requests': packagedata})
    


def PackagePayment(request,pid):
    package = tbl_packagerequest.objects.get(id=pid)
    amount = int(package.package.package_amount)*.10
    if request.method == "POST":
        package.packagerequest_status = 3
        package.save()
        return redirect("User:Loader")
    else:
        return render(request,"User/Payment.html",{"amount":amount})