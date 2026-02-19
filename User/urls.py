from django.urls import path,include 
from User import views
app_name="User"
urlpatterns = [
    path('HomePage',views.HomePage,name="HomePage"),
    path('MyProfile',views.MyProfile,name="MyProfile"),
    path('EditProfile',views.EditProfile,name="EditProfile"),
    path('ChangePassword',views.ChangePassword,name="ChangePassword"),
    path('Complaint',views.Complaint,name="Complaint"),
   
    path('viewproduct/', views.ViewProduct, name='ViewProduct'),
    path('category/<int:id>/', views.CategoryProducts, name='CategoryProducts'),
    path('viewmore/<int:id>/', views.viewmore, name='viewmore'),

    path('ViewAgency',views.ViewAgency,name="ViewAgency"),
    path('ViewPackage/<int:id>',views.ViewPackage,name="ViewPackage"),
    path('ViewLocation',views.ViewLocation,name="ViewLocation"),
    path('CustomRequest/<int:id>',views.CustomRequest,name="CustomRequest"), 
    path('MyCustomRequest/',views.MyCustomRequest,name="MyCustomRequest"),
    path('delMyCustomRequest/<int:id>',views.delMyCustomRequest,name="delMyCustomRequest"),
    path('AddCart/<int:pid>/', views.AddCart, name='AddCart'),
    path('BuyNow/<int:pid>/', views.BuyNow, name='BuyNow'),
    path('MyCart/', views.MyCart, name='MyCart'),
    path('DelCart/<int:did>/', views.DelCart, name='DelCart'),
    path('CartQty/', views.CartQty, name='CartQty'),
    path('Payment/', views.Payment, name='Payment'),
    path('Loader/', views.Loader, name='Loader'),
    path('Payment_suc/', views.Payment_suc, name='Payment_suc'),
    path('MyBooking/', views.MyBooking, name='MyBooking'),
    path('cancel/<int:id>/', views.cancel, name='cancel'),
    path('PackageRequest/<int:id>',views.PackageRequest,name="PackageRequest"), 
    path('MyPackageRequest/',views.MyPackageRequest,name="MyPackageRequest"),
    path('PackagePayment/<int:pid>/', views.PackagePayment, name='PackagePayment'),
    path('rating/<int:mid>',views.rating,name="rating"),  
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),
    path('viewrating/<int:mid>',views.viewrating,name="viewrating"),
    path('chatpage/<int:id>',views.chatpage,name="chatpage"),
    path('ajaxchat/',views.ajaxchat,name="ajaxchat"),
    path('ajaxchatview/',views.ajaxchatview,name="ajaxchatview"),
    path('clearchat/',views.clearchat,name="clearchat"),
    








  
]