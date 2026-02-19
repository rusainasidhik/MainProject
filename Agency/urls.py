from django.urls import path,include 
from Agency import views
app_name="Agency"
urlpatterns = [
    path('HomePage',views.HomePage,name="HomePage"),
    path('MyProfile',views.MyProfile,name="MyProfile"),
    path('EditProfile',views.EditProfile,name="EditProfile"),
    path('ChangePassword',views.ChangePassword,name="ChangePassword"),
    path('Package/',views.package,name="Package"),
    path('AddPackagelocation/<int:id>',views.addpackagelocation,name="AddPackagelocation"),
    path('ajaxlocation/',views.ajaxlocation,name="ajaxlocation"),
    path('delpackage/<int:id>',views.delpackage,name="delpackage"),
    path('delpackagelocation/<int:id>',views.delpackagelocation,name="delpackagelocation"),
    path('ViewCustomRequest/',views.ViewCustomRequest,name="ViewCustomRequest"),
    path('delcustomrequest/<int:id>',views.delcustomrequest,name="delcustomrequest"),
    path('LocationRequest/',views.LocationRequest,name="LocationRequest"),
    path('dellocationrequest/<int:id>',views.dellocationrequest,name="dellocationrequest"),
    path('AddOffer/<int:id>',views.AddOffer,name="AddOffer"),
    path('ViewPackageBooking/',views.ViewPackageBooking,name="ViewPackageBooking"),
    path('approverequest/<int:aid>',views.approverequest,name="approverequest"),
    path('rejectrequest/<int:rid>',views.rejectrequest,name="rejectrequest"),
    path('acceptrequest/<int:id>',views.acceptrequest,name="acceptrequest"),
    path('rejectrequest/<int:id>',views.rejectrequest,name="rejectrequest"),

    path('chatpage/<int:id>',views.chatpage,name="chatpage"),
    path('ajaxchat/',views.ajaxchat,name="ajaxchat"),
    path('ajaxchatview/',views.ajaxchatview,name="ajaxchatview"),
    path('clearchat/',views.clearchat,name="clearchat"),






]