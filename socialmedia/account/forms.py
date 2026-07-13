from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class UserRegisterForm(forms.Form):
    username = forms.CharField(label="Username", max_length=30,
                               widget=forms.TextInput(attrs={"class": "form-control col-md-6 mb-3",
                                                             "placeholder": "Enter your username"
                                                             }))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={"class": "form-control col-md-6 mb-3 mt-1",
                                                                           "placeholder": "Enter your email"
                                                                           }))
    password = forms.CharField(label="Password",
                               widget=forms.PasswordInput(attrs={"class": "form-control col-md-6 mb-4 mt-1",
                                                                 "placeholder": "Enter your password"}))
    confirmpassword = forms.CharField(label="Confirm password",
                                      widget=forms.PasswordInput(attrs={"class": "form-control col-md-6 mb-4 mt-1",
                                                                        "placeholder": "Enter your password again"}))

    def clean_username(self):
        username = self.cleaned_data['username']
        user = User.objects.filter(username=username).exists()
        if user:
            raise ValidationError("This username already exists")
        return username

    def clean_email(self):
        email = self.cleaned_data['email']
        user = User.objects.filter(email=email).exists()
        if user:
            raise ValidationError("This email already exists")
        return email

    def clean(self):
        cd = super().clean()
        p1 = cd.get("password")
        p2 = cd.get("confirmpassword")

        if p1 and p2 and p1 != p2:
            raise ValidationError("Password not match")


class UserLoginForm(forms.Form):
    email = forms.EmailField(label="Email",
                               widget=forms.EmailInput(attrs={"class": "form-control col-md-6 mb-3 mt-1",
                                                             "placeholder": "Enter your email"
                                                             }))
    password = forms.CharField(label="Password",
                               widget=forms.PasswordInput(attrs={"class": "form-control col-md-6 mb-4 mt-1",
                                                                 "placeholder": "Enter your password again"}))
