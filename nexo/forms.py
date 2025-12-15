from django import forms
from django.contrib.auth.models import User
from .models import Car, Contact


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = "__all__"


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = [
            "name",
            "registration_number",
            "price_per_day",
            "image",
        ]
