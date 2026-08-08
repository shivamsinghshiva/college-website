from django.shortcuts import render,HttpResponse
from general.models import *
# Create your views here.
def dashboard(request):
    if request.session.has_key('aid'):
        contact_count = ContactModel.objects.count()
        admin_count = LoginModel.objects.count()
        faculty_count = FacultyModel.objects.count()
        registration_count = RegistrationModel.objects.count()
        return render(
            request,
            "AdminZone/dashboard.html",
            {
                "contact_count": contact_count,
                "admin_count": admin_count,
                "faculty_count": faculty_count,
                "registration_count": registration_count,
            }
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def ContactMgmt(request):
    if request.session.has_key('aid'):
        data = ContactModel.objects.all()
        return render(request, "AdminZone/ContactMgmt.html", {'data':data})
    else:
      return HttpResponse("<script>alert('Welcome');window.location.href='/ContactMgmt/'</script>")
def logout(request):
    if request.session.has_key('aid'):
     return render(request, "AdminZone/logout.html")
    else:
     return HttpResponse("<script>alert('Welcome');window.location.href='/logout'</script>")
def staffdetail(request):
    if request.session.has_key("aid"):
     return render(request, "AdminZone/staffdetail.html")
    else:
     return HttpResponse("<script>alert('Welcome');window.location.href='/staffdetail'</script>")
def FacultyMgmt(request):
    if request.session.has_key('aid'):
        data = FacultyModel.objects.all()

        return render(
            request,
            "AdminZone/FacultyMgmt.html",
            {
                "data": data
            }
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def RegistrationMgmt(request):
    if request.session.has_key("aid"):
        data = RegistrationModel.objects.all()

        return render(
            request,
            "AdminZone/RegistrationMgmt.html",
            {
                "data": data
            }
        )
def AddRegistration(request):
    if request.session.has_key("aid"):

        if request.method == "POST":
            name = request.POST["name"]
            father_name = request.POST["father_name"]
            mobile = request.POST["mobile"]
            email = request.POST["email"]
            course = request.POST["course"]
            address = request.POST["address"]

            RegistrationModel.objects.create(
                name=name,
                father_name=father_name,
                mobile=mobile,
                email=email,
                course=course,
                address=address
            )

            return HttpResponse(
                "<script>"
                "alert('Registration added successfully');"
                "window.location.href='/RegistrationMgmt/';"
                "</script>"
            )

        return render(
            request,
            "AdminZone/AddRegistration.html"
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def AddFaculty(request):
    if request.session.has_key('aid'):

        if request.method == "POST":

            name = request.POST["name"]
            designation = request.POST["designation"]
            department = request.POST["department"]
            email = request.POST["email"]
            mobile = request.POST["mobile"]

            FacultyModel.objects.create(
                name=name,
                designation=designation,
                department=department,
                email=email,
                mobile=mobile
            )

            return HttpResponse(
                "<script>"
                "alert('Faculty added successfully');"
                "window.location.href='/FacultyMgmt/';"
                "</script>"
            )

        return render(
            request,
            "AdminZone/AddFaculty.html"
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def ChangePassword(request):
    if request.session.has_key("aid"):
     return render(request, "AdminZone/ChangePassword.html")
    else:
     return HttpResponse("<script>alert('Welcome');window.location.href='/login'</script>")
def ALogout(request):
    if request.session.has_key("aid"):
        del request.session["aid"]

    return HttpResponse(
        "<script>"
        "alert('Logged out successfully');"
        "window.location.href='/login/';"
        "</script>"
    )
def ViewProfile(request):
    if request.session.has_key("aid"):
        aid = request.session["aid"]
        data = LoginModel.objects.get(email=aid)

        return render(
            request,
            "AdminZone/ViewProfile.html",
            {"data": data}
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def EditProfile(request):
    if request.session.has_key("aid"):
        aid = request.session["aid"]
        data = LoginModel.objects.get(email=aid)

        if request.method == "POST":
            new_email = request.POST["email"]

            old_email = data.email
            data.email = new_email
            data.save()

            request.session["aid"] = new_email

            return HttpResponse(
                "<script>"
                "alert('Profile updated successfully');"
                "window.location.href='/ViewProfile/';"
                "</script>"
            )

        return render(
            request,
            "AdminZone/EditProfile.html",
            {"data": data}
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def ChangePassData(request):
    if request.session.has_key('aid'):

        npass = request.POST["npass"]
        cpass = request.POST["cpass"]

        if npass == cpass:

            aid = request.session["aid"]

            login = LoginModel.objects.get(email=aid)

            login.password = npass
            login.save()

            del request.session["aid"]

            return HttpResponse(
                "<script>"
                "alert('Password changed successfully');"
                "window.location.href='/login/';"
                "</script>"
            )

        else:

            return HttpResponse(
                "<script>"
                "alert('Please confirm password');"
                "window.location.href='/ChangePassword/';"
                "</script>"
            )

    else:

        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def delContact(request, id):
    if request.session.has_key('aid'):
        cdata = ContactModel.objects.get(id=id)
        cdata.delete()

        return HttpResponse(
            "<script>"
            "alert('Record Deleted');"
            "window.location.href='/ContactMgmt/';"
            "</script>"
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def DeleteFaculty(request, id):
    if request.session.has_key("aid"):
        faculty = FacultyModel.objects.get(id=id)
        faculty.delete()

        return HttpResponse(
            "<script>"
            "alert('Faculty deleted successfully');"
            "window.location.href='/FacultyMgmt/';"
            "</script>"
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def DeleteRegistration(request, id):
    if request.session.has_key("aid"):
        registration = RegistrationModel.objects.get(id=id)
        registration.delete()

        return HttpResponse(
            "<script>"
            "alert('Registration deleted successfully');"
            "window.location.href='/RegistrationMgmt/';"
            "</script>"
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )
def EditRegistration(request, id):
    if request.session.has_key("aid"):
        data = RegistrationModel.objects.get(id=id)

        if request.method == "POST":
            data.name = request.POST["name"]
            data.father_name = request.POST["father_name"]
            data.mobile = request.POST["mobile"]
            data.email = request.POST["email"]
            data.course = request.POST["course"]
            data.address = request.POST["address"]

            data.save()

            return HttpResponse(
                "<script>"
                "alert('Registration updated successfully');"
                "window.location.href='/RegistrationMgmt/';"
                "</script>"
            )

        return render(
            request,
            "AdminZone/EditRegistration.html",
            {"data": data}
        )

    else:
        return HttpResponse(
            "<script>"
            "alert('Please login first');"
            "window.location.href='/login/';"
            "</script>"
        )