from django.urls import path,include 
from Admin import views
app_name="Admin"
urlpatterns = [
    path('HomePage',views.HomePage,name="HomePage"),
    path('Adminregistration',views.Adminregistration,name="Adminregistration"),
    path('District/',views.District,name="District"),
    path('Category/',views.Category,name="Category"),
    path('deldistrict/<int:id>',views.deldistrict,name="deldistrict"),
    path('delcategory/<int:id>',views.delcategory,name="delcategory"),
    path('editdistrict/<int:id>',views.editdistrict,name="editdistrict"),
    path('editcategory/<int:id>',views.editcategory,name="editcategory"),
    path('deladmin/<int:id>',views.deladmin,name="deladmin"),
    path('editadmin/<int:id>',views.editadmin,name="editadmin"),
    path('Place',views.place,name="Place"),
    path('Subcategory',views.subcategory,name="Subcategory"),
    path('delplace/<int:did>',views.delplace,name="delplace"),
    path('editplace/<int:eid>',views.editplace,name="editplace"),
    path('delsub/<int:did>',views.delsub,name="delsub"),
    path('editsub/<int:eid>',views.editsub,name="editsub"),
    path('UserList',views.UserList,name="UserList"),
    path('product',views.product,name="product"),
    path('delproduct/<int:id>',views.delproduct,name="delproduct"),
    path('editproduct/<int:id>',views.editproduct,name="editproduct"),
    path('Addgallery/<int:id>',views.Addgallery,name="Addgallery"),
    path('delgallery/<int:id>',views.delgallery,name="delgallery"),
    path('Agencyverification',views.Agencyverification,name="Agencyverification"),
    path('State',views.State,name="State"),
    path('delstate/<int:id>',views.delstate,name="delstate"),
    path('editstate/<int:id>',views.editstate,name="editstate"),
    path('Location/',views.location,name="Location"),
    path('ajaxdistrict/',views.ajaxdistrict,name="ajaxdistrict"),
    path('ajaxplace/',views.ajaxplace,name="ajaxplace"),
    path('dellocation/<int:id>',views.dellocation,name="dellocation"),
    path('Gallery/<int:id>',views.Gallery,name="Gallery"),
    path('dellocationgallery/<int:id>',views.dellocationgallery,name="dellocationgallery"),
    path('Stock/<int:id>',views.Stock,name="Stock"),
    path('ViewLocationRequest/',views.ViewLocationRequest,name="ViewLocationRequest"),
    path('acceptrequest/<int:aid>',views.acceptrequest,name="acceptrequest"),
    path('rejectrequest/<int:rid>',views.rejectrequest,name="rejectrequest"),
    path('Country/',views.Country,name="Country"),
    path('delcountry/<int:id>',views.delcountry,name="delcountry"),
    path('editcountry/<int:id>',views.editcountry,name="editcountry"),
    path('ajaxstate/',views.ajaxstate,name="ajaxstate"),
    path('ViewBookings/',views.ViewBookings,name="ViewBookings"),
    path('orderpack/<int:id>',views.orderpack,name="orderpack"),
    path('ordership/<int:id>',views.ordership,name="ordership"),
    path('orderfordelivery/<int:id>',views.orderfordelivery,name="orderfordelivery"),
    path('delivery/<int:id>',views.delivery,name="delivery"),
    path('editlocation/<int:id>',views.editlocation,name="editlocation"),








   
]