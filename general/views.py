from django.conf import settings
from django.core.mail import send_mail
from django.http import HttpResponse
from django.shortcuts import render
from .models import ContactModel, LoginModel


# Public Website
def index(request):
    return render(request, "index.html")


def course(request):
    return render(request, "course.html")


def faculty(request):
    return render(request, "faculty.html")


def contact(request):
    return render(request, "contact.html")


def about(request):
    return render(request, "about.html")


def form(request):
    return render(request, "form.html")


def login(request):
    return render(request, "login.html")


# Contact Form
def ContactData(request):
    try:
        name = request.POST["name"]
        mobile = request.POST["mobile"]
        email = request.POST["email"]
        subject = request.POST["subject"]
        message = request.POST["message"]

        data = ContactModel(
            name=name,
            mobile=mobile,
            email=email,
            subject=subject,
            message=message
        )

        data.save()

        send_mail(
            "Contact Mail",
            "Hello " + name + ", Thanks for enquiry",
            settings.EMAIL_HOST_USER,
            [email],
        )

        return HttpResponse(
            "<script>"
            "alert('Thanks For Enquiry');"
            "window.location.href='/contact/';"
            "</script>"
        )

    except Exception as e:
        print("Contact Error:", e)

        return HttpResponse(
            "<script>"
            "alert('Unable to submit enquiry. Please try again.');"
            "window.location.href='/contact/';"
            "</script>"
        )


# Custom Admin Login
def LoginData(request):

    if request.method != "POST":
        return HttpResponse(
            "<script>"
            "window.location.href='/login/';"
            "</script>"
        )

    adminid = request.POST.get("admin")
    password = request.POST.get("password")

    try:
        aid = LoginModel.objects.get(email=adminid)

        if aid.password == password:

            # Create custom admin session
            request.session["aid"] = aid.email

            return HttpResponse(
                "<script>"
                "alert('Welcome to Admin Zone');"
                "window.location.href='/dashboard/';"
                "</script>"
            )

        else:

            return HttpResponse(
                "<script>"
                "alert('Invalid email or password');"
                "window.location.href='/login/';"
                "</script>"
            )

    except LoginModel.DoesNotExist:

        return HttpResponse(
            "<script>"
            "alert('Invalid email or password');"
            "window.location.href='/login/';"
            "</script>"
        )