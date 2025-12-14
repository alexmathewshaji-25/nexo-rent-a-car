from django import forms
from django.contrib.auth.models import User
from .models import Cab, Contact

class CabForm(forms.ModelForm):
    class Meta:
        model = Cab
        fields = "__all__"

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = "__all__"

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = User
        fields = ['username', 'email', 'password']
