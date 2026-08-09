from django.db import models


class ContactModel(models.Model):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=150)
    email = models.CharField(max_length=150)
    subject = models.CharField(max_length=100)
    message = models.TextField(max_length=500)


class LoginModel(models.Model):
    email = models.EmailField(max_length=150)
    password = models.CharField(max_length=150)


class FacultyModel(models.Model):
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    email = models.EmailField(max_length=150)
    mobile = models.CharField(max_length=20)


class RegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=20)
    email = models.EmailField(max_length=150)
    course = models.CharField(max_length=100)
    address = models.TextField(max_length=300)


# Comment Model
class CommentModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=150)
    comment = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name