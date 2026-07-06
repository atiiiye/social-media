from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class UserRegisterForm(forms.Form):
    username = forms.CharField(max_length=30, widget=forms.TextInput(attrs={"class": "form-control col-md-6 mb-3",
                                                             "placeholder": "Enter your username"
                                                             }))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"class": "form-control col-md-6 mb-3",
                                                            "placeholder": "Enter your email"
                                                            }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={"class": "form-control col-md-6 mb-4",
                                                                 "placeholder": "Enter your password"}))
    def clean_username(self):
        username = self.cleaned_data['username']
        user = User.objects.filter(username=username).exists()
        if user :
            raise ValidationError("This username already exists")
        return username

    def clean_email(self):
        email = self.cleaned_data['email']
        user = User.objects.filter(email=email).exists()
        if user :
            raise ValidationError("This email already exists")
        return email