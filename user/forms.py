from django import forms
from .models import CustomUser

class LoginForm(forms.Form):
    phone_number = forms.CharField(label="Telefon raqam")
    # email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)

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
        