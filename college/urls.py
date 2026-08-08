"""
URL configuration for college project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from general import views
from AdminZone import views as ad
urlpatterns = [

path('admin/', admin.site.urls),
path('', views.index),
path('course/',views.course),
path('faculty/',views.faculty),
path('contact/',views.contact),
path('about/',views.about),
path('form/',views.form),
path('login/',views.login),
path('ContactData/',views.ContactData),
path('ChangePassword/',ad.ChangePassword),
path("ViewProfile/", ad.ViewProfile, name="ViewProfile"),
path("EditProfile/", ad.EditProfile, name="EditProfile"),
path('ContactMgmt/',ad.ContactMgmt),
path('logout/',ad.logout),
path('staffdetail/',ad.staffdetail),
path("FacultyMgmt/", ad.FacultyMgmt, name="FacultyMgmt"),
path("AddFaculty/", ad.AddFaculty, name="AddFaculty"),
path("DeleteFaculty/<int:id>/", ad.DeleteFaculty, name="DeleteFaculty"),
path("RegistrationMgmt/", ad.RegistrationMgmt, name="RegistrationMgmt"),
path("AddRegistration/", ad.AddRegistration, name="AddRegistration"),
path("DeleteRegistration/<int:id>/", ad.DeleteRegistration, name="DeleteRegistration"),
path("EditRegistration/<int:id>/", ad.EditRegistration, name="EditRegistration"),
path('dashboard/',ad.dashboard),
path('LoginData/',views.LoginData),
path('ALogout/',ad.ALogout),
path('ChangePassData/',ad.ChangePassData),
path('delContact/<int:id>/', ad.delContact, name='delContact'),
]



