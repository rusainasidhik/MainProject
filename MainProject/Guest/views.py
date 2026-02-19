from django.shortcuts import render,redirect
from Admin.models import *
from Guest.models import *
# Create your views here.
def index(request):
    return render(request,'Guest/index.html')
def UserRegistration(request):
    district= tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('num_contact')
        address=request.POST.get('txt_address')
        password=request.POST.get('txt_password')
        photo=request.FILES.get('file_photo')
        place=tbl_place.objects.get(id=request.POST.get('txt_place'))
        checkemail = tbl_userreg.objects.filter(user_email=email).count()
        if checkemail > 0:
            return render(request,'Guest/UserRegistration.html',{'msg':"Email Already Existing"})
        else:
            tbl_userreg.objects.create(user_name=name,user_email=email,user_contact=contact,user_address=address,user_password=password,user_photo=photo,place=place)
            return render(request,'Guest/UserRegistration.html')
    else:
        return render(request,'Guest/UserRegistration.html',{'districtdata':district})
def ajaxplace(request):
    did=request.GET.get("did")
    place=tbl_place.objects.filter(district=did)
    return render(request,"Guest/AjaxPlace.html",{'placedata':place})
def Login(request):
    if request.method=="POST":
        email=request.POST.get('txt_email')
        password=request.POST.get('txt_password')
        admincount=tbl_adminregistration.objects.filter(admin_email=email,admin_password=password).count()
        usercount=tbl_userreg.objects.filter(user_email=email,user_password=password).count()
        agencycount=tbl_agency.objects.filter(agency_email=email,agency_password=password).count()
        if admincount > 0:
            admindata=tbl_adminregistration.objects.get(admin_email=email,admin_password=password)
            request.session['aid']=admindata.id
            return redirect('Admin:HomePage')
        elif usercount > 0:
            userdata=tbl_userreg.objects.get(user_email=email,user_password=password)
            request.session['uid']=userdata.id
            return redirect('User:HomePage')
        elif agencycount > 0:
            agencydata=tbl_agency.objects.get(agency_email=email,agency_password=password)
            request.session['cid']=agencydata.id
            return redirect('Agency:HomePage')
        return render(request,'Guest/Login.html',{'msg':"invalid email or password.."})
    else:
        return render(request,'Guest/Login.html')
def Agencyregistration(request):
    district=tbl_district.objects.all()
    if request.method=="POST":
        name=request.POST.get('txt_name')
        email=request.POST.get('txt_email')
        contact=request.POST.get('num_contact')
        address=request.POST.get('txt_address')
        logo=request.FILES.get('file_photo')
        license=request.FILES.get('file_photo')
        password=request.POST.get('txt_password')
        place=tbl_place.objects.get(id=request.POST.get('txt_place'))
        checkemail = tbl_agency.objects.filter(agency_email=email).count()
        if checkemail > 0:
            return render(request,'Guest/Agencyregistration.html',{'msg':"Email Already Existing"})
        else:
            tbl_agency.objects.create(agency_name=name,agency_email=email,agency_contact=contact,agency_address=address,agency_logo=logo,agency_license=license,agency_password=password,place=place)
            return render(request,'Guest/Agencyregistration.html',{'msg':'data inserted'})
    else:
        return render(request,'Guest/Agencyregistration.html',{'districtdata':district})
def ajaxplace(request):
    did=request.GET.get("did")
    place=tbl_place.objects.filter(district=did)
    return render(request,"Guest/AjaxPlace.html",{'placedata':place})