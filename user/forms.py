from django import forms
from .models import CustomUser
import re

class LoginForm(forms.Form):
    phone_number = forms.CharField(label="Telefon raqam")
    password = forms.CharField(widget=forms.PasswordInput)
    
    def clean_phone_number(self):
        phone = self.cleaned_data['phone_number']
        pattern = r'^\+998\d{9}$' 

        if not re.match(pattern, phone):
            raise forms.ValidationError("Please enter the correct phone number!")
        
        return phone


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    password2 = forms.CharField(label="Parolni tasdiqlang", widget=forms.PasswordInput)

    class Meta:
        model = CustomUser
        fields = ["phone_number"]

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password")
        p2 = cleaned_data.get("password2")

        if p1 and p2 and (p1 != p2):
            raise forms.ValidationError("Parollar mos emas!")
        
        return cleaned_data
        