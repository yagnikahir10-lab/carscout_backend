from django.contrib.auth.forms import UserCreationForm
from .models import User
from django import forms

class UserSignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email','name','phone_number', 'gender','role','password1','password2']
        widgets = {
            'password1':forms.PasswordInput(),
            'password2':forms.PasswordInput(),
            'gender': forms.RadioSelect(choices=User.GenderChoices.choices),
        }
    
class UserLoginForm(forms.Form):
       email = forms.EmailField()
       password = forms.CharField(widget=forms.PasswordInput())
       
class ForgotPasswordForm(forms.Form):

    email = forms.EmailField()

class ResetPasswordForm(forms.Form):

    password1 = forms.CharField(
        widget=forms.PasswordInput()
    )

    password2 = forms.CharField(
        widget=forms.PasswordInput()
    )
    