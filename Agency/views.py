from django.shortcuts import render,redirect
from Guest.models import *
from Agency.models import *
from User.models import *
from django.db.models import Q
from datetime import datetime, timedelta , time, datetime
from django.http import JsonResponse
# Create your views here.
def HomePage(request):
    if 'cid' in request.session:
        return render(request,'Agency/HomePage.html')
    else:
        return redirect("Guest:Login")  
def MyProfile(request):
    if 'cid' in request.session:
        agency=tbl_agency.objects.get(id=request.session['cid'])
        return render(request,'Agency/MyProfile.html',{'agency':agency})
    else:
        return redirect("Guest:Login")  
def EditProfile(request):
    if 'cid' in request.session:
        agencydata=tbl_agency.objects.get(id=request.session['cid'])
        if request.method=="POST":
            name=request.POST.get('txt_name')
            email=request.POST.get('txt_email')
            contact=request.POST.get('num_contact')
            address=request.POST.get('txt_address')
            agencydata.agency_name=name
            agencydata.agency_email=email
            agencydata.agency_contact=contact
            agencydata.agency_address=address
            agencydata.save()
            return redirect("Agency:MyProfile")
        else:
            return render(request,'Agency/EditProfile.html',{'agencydata':agencydata})
    else:
        return redirect("Guest:Login")  
def ChangePassword(request):
    if 'cid' in request.session:
        agency=tbl_agency.objects.get(id=request.session['cid'])
        agencypassword = agency.agency_password
        if request.method=="POST":
            old=request.POST.get('txt_old')
            new=request.POST.get('txt_new')
            confirm=request.POST.get('txt_confirm')
            if agencypassword == old:
                if new == confirm:
                    agency.agency_password = new
                    agency.save()
                    return redirect("Agency:MyProfile")
                else:
                    return render((request,'Agency/ChangePassword.html',{'msg':"Password Mismatch"}))
            else:
                return render((request,'Agency/ChangePassword.html',{'msg':"Password Incorrect"}))
        else:
            return render(request,'Agency/ChangePassword.html')
    else:
        return redirect("Guest:Login")  
def package(request):
    if 'cid' in request.session:
        data=tbl_packagehead.objects.all()
        if request.method=="POST":
            name=request.POST.get('txt_name')
            details=request.POST.get('txt_details')
            amount=request.POST.get('num_amount')
            file=request.FILES.get('file_photo')
            agencyid=tbl_agency.objects.get(id=request.session['cid'])
            checkpackage = tbl_packagehead.objects.filter(package_name=name).count()
            if checkpackage > 0:
                return render(request,'Agency/Package.html',{'msg':"Package Already Existing"})
            else:
                tbl_packagehead.objects.create(package_name=name,package_details=details,package_amount=amount,package_file=file,agency=agencyid)
                return redirect("Agency:Package")
        else:
            return render(request,'Agency/Package.html',{'package':data})
    else:
        return redirect("Guest:Login")  
def delpackage(request,id):
    if 'cid' in request.session:
        tbl_packagehead.objects.get(id=id).delete()
        return redirect("Agency:Package")
    else:
        return redirect("Guest:Login")
def ajaxdistrict(request):
    data= tbl_district.objects.filter(state=request.GET.get("did"))
    return render(request,"Admin/AjaxDistrict.html",{'data':data})

def ajaxplace(request):
    data= tbl_place.objects.filter(district=request.GET.get("did"))
    return render(request,"Admin/AjaxPlace.html",{'data':data})

def addpackagelocation(request,id):
    if 'cid' in request.session:
        data=tbl_packagebody.objects.all()
        state=tbl_state.objects.all()
        if request.method=="POST":
            state=tbl_state.objects.get(id=request.POST.get('sel_state'))
            details=request.POST.get('txt_details')
            locationid=tbl_location.objects.get(id=request.POST.get("sel_location")) 
            packageid=tbl_packagehead.objects.get(id=id)
            tbl_packagebody.objects.create(packagebody_details=details,location=locationid,package=packageid)
            return render(request,'Agency/AddPackagelocation.html',{'msg':'data inserted'})   
        else:
            return render(request,'Agency/AddPackagelocation.html',{'state':state,'packagelocation':data})
    else:
        return redirect("Guest:Login")  
def ajaxlocation(request):
    data= tbl_location.objects.filter(place=request.GET.get("did"))
    return render(request,"Agency/Ajaxlocation.html",{'data':data})
def delpackagelocation(request,id):
    if 'cid' in request.session:
        tbl_packagebody.objects.get(id=id).delete()
        return redirect("Agency:Package")
    else:
        return redirect("Guest:Login")
def ViewCustomRequest(request):
    if 'cid' in request.session:
        requestdata=tbl_customrequest.objects.all()
        return render(request,'Agency/ViewCustomRequest.html',{'customrequest':requestdata})  
    else:
        return redirect("Guest:Login")
def delcustomrequest(request,id):
    if 'cid' in request.session:
        tbl_customrequest.objects.get(id=id).delete()
        return redirect("Agency:ViewCustomRequest") 
    else:
        return redirect("Guest:Login")
def LocationRequest(request):
    if 'cid' in request.session:
        data=tbl_locationrequest.objects.all()
        state=tbl_state.objects.all()
        if request.method=="POST":
            agencyid=tbl_agency.objects.get(id=request.session['cid'])
            state=tbl_state.objects.get(id=request.POST.get('sel_state'))
            details=request.POST.get('txt_details')
            details=request.POST.get('txt_location')
            photo=request.FILES.get('file_photo')
            placeid=tbl_place.objects.get(id=request.POST.get("sel_place")) 
            tbl_locationrequest.objects.create(locationrequest_details=details,locationrequest_photo=photo,place=placeid,agency=agencyid)
            return render(request,'Agency/LocationRequest.html',{'msg':'data inserted'})   
        else:
            return render(request,'Agency/LocationRequest.html',{'state':state,'location':data})
    else:
        return redirect("Guest:Login")  
def dellocationrequest(request,id):
    if 'cid' in request.session:
        tbl_locationrequest.objects.get(id=id).delete()
        return redirect("Agency:LocationRequest") 
    else:
        return redirect("Guest:Login")

def AddOffer(request,id):
        data=tbl_packagehead.objects.all()
        if request.method=="POST":
            fromdate=request.POST.get('txt_from')
            todate=request.POST.get('txt_todate')
            percentage=request.POST.get('txt_percentage')
            packageid=tbl_packagehead.objects.get(id=id)
            tbl_offer.objects.create(offer_fromdate=fromdate,offer_todate=todate,offer_percentage=percentage,package=packageid)
            return render(request,'Agency/Package.html',{'msg':'data inserted'})   
        else:
            return render(request,'Agency/AddOffer.html')

def ViewPackageBooking(request):
    requestdata = tbl_packagerequest.objects.filter(package__agency=request.session['aid']).order_by('-packagerequest_date')
    return render(request, 'Agency/ViewPackageBooking.html', {'packagebooking': requestdata})

def approverequest(request,aid):
        packagereq=tbl_packagerequest.objects.get(id=aid)
        packagereq.packagerequest_status=1
        packagereq.save()
        return redirect("Agency:ViewPackageBooking")
def rejectrequest(request,rid):
        packagereq=tbl_packagerequest.objects.get(id=rid)
        packagereq.packagerequest_status=2
        packagereq.save()
        return redirect("Agency:ViewPackageBooking")
def acceptrequest(request,id):
        customreq=tbl_customrequest.objects.get(id=id)
        customreq.customrequest_status=1
        customreq.save()
        return redirect("Agency:ViewCustomRequest")
def rejectrequest(request,id):
        customreq=tbl_customrequest.objects.get(id=id)
        customreq.agency_status=2
        customreq.save()
        return redirect("Agency:ViewCustomRequest")

def chatpage(request,id):
    user  = tbl_userreg.objects.get(id=id)
    return render(request,"Agency/Chat.html",{"user":user})

def ajaxchat(request):
    from_agency = tbl_agency.objects.get(id=request.session["aid"])
    to_user = tbl_userreg.objects.get(id=request.POST.get("tid"))
    tbl_chat.objects.create(chat_content=request.POST.get("msg"),chat_time=datetime.now(),agency_from=from_agency,user_to=to_user,chat_file=request.FILES.get("file"))
    return render(request,"Agency/Chat.html")

def ajaxchatview(request):
    tid = request.GET.get("tid")
    agency = tbl_agency.objects.get(id=request.session["aid"])
    chat_data = tbl_chat.objects.filter((Q(agency_from=agency) | Q(agency_to=agency)) & (Q(user_from=tid) | Q(user_to=tid))).order_by('chat_time')
    return render(request,"Agency/ChatView.html",{"data":chat_data,"tid":int(tid)})

def clearchat(request):
    tbl_chat.objects.filter(Q(agency_from=request.session["aid"]) & Q(user_to=request.GET.get("tid")) | (Q(user_from=request.GET.get("tid")) & Q(agency_to=request.session["aid"]))).delete()
    return JsonResponse({"msg":"Chat Deleted Sucessfully...."})