"""
URL configuration for college project.

The `urlpatterns` list routes URLs to views.
"""

from django.contrib import admin
from django.urls import path

from general import views
from AdminZone import views as ad


urlpatterns = [

    # Django Admin
    path('admin/', admin.site.urls),

    # Public Website
    path('', views.index),
    path('course/', views.course),
    path('faculty/', views.faculty),
    path('contact/', views.contact),
    path('about/', views.about),
    path('form/', views.form),
    path('login/', views.login),

    # Contact Form
    path('ContactData/', views.ContactData),

    # Online Registration Form
    path(
        'SubmitRegistration/',
        views.SubmitRegistration,
        name='SubmitRegistration'
    ),

    # Admin Login
    path('LoginData/', views.LoginData),

    # Admin Dashboard
    path('dashboard/', ad.dashboard),

    # Contact Management
    path('ContactMgmt/', ad.ContactMgmt),
    path('delContact/<int:id>/', ad.delContact, name='delContact'),

    # Faculty Management
    path('FacultyMgmt/', ad.FacultyMgmt, name='FacultyMgmt'),
    path('AddFaculty/', ad.AddFaculty, name='AddFaculty'),
    path(
        'DeleteFaculty/<int:id>/',
        ad.DeleteFaculty,
        name='DeleteFaculty'
    ),

    # Registration Management
    path(
        'RegistrationMgmt/',
        ad.RegistrationMgmt,
        name='RegistrationMgmt'
    ),
    path(
        'AddRegistration/',
        ad.AddRegistration,
        name='AddRegistration'
    ),
    path(
        'DeleteRegistration/<int:id>/',
        ad.DeleteRegistration,
        name='DeleteRegistration'
    ),
    path(
        'EditRegistration/<int:id>/',
        ad.EditRegistration,
        name='EditRegistration'
    ),

    # Profile
    path(
        'ViewProfile/',
        ad.ViewProfile,
        name='ViewProfile'
    ),
    path(
        'EditProfile/',
        ad.EditProfile,
        name='EditProfile'
    ),

    # Password
    path(
        'ChangePassword/',
        ad.ChangePassword
    ),
    path(
        'ChangePassData/',
        ad.ChangePassData
    ),

    # Logout
    path('logout/', ad.logout),
    path('ALogout/', ad.ALogout),

    # Staff
    path('staffdetail/', ad.staffdetail),
]