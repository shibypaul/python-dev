from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home_Page'),
    path('home/',views.home,name='home_Page'),
    path('aboutus/',views.about_Us,name='about_us_Page'),
    path('contact/',views.contact,name='contact_Page'),
    path('registration/',views.register,name='registration_Page'),
    path('login/',views.login,name='login_Page'),
    path('displayUser/',views.displayUser,name='display_User'),
    path('userHome/',views.user_Home,name="userHome_Page"),
    path('userAddContact/',views.user_AddContact,name="userAddContact_Page"),
    path('userSearch/',views.user_Search,name="userSearch_Page"),
    path('userViewContacts/',views.user_ViewContacts,name="user_ViewContacts_Page"),
    path('UserEditContact/<str:em>',views.user_EditContact,name="user_EditContact_Page"),
    path('UserDeleteContact/<str:em>',views.user_DeleteContact,name="user_DeleteContact"),
    path('logout/',views.logout,name="user_Logout"),
    path('gallery/',views.Gallery,name="user_Gallery"),
    path('galleryView/',views.GalleryView,name="user_GalleryView"),
    path('changePassword/',views.changePassword,name="user_changePassword"),
    path('userProfileEdit/',views.user_EditProfile,name="user_EditProfile"),
    path('adminhome/',views.adminHome,name='admin_home_Page'),
    path('adminDeleteUser/<int:id>/',views.admin_DeleteUser,name="admin_DeleteUser"),
    
]

