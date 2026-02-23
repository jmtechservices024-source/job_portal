from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Profile

class RegistrationForm(UserCreationForm):
    role = forms.ChoiceField(choices=Profile.USER_ROLES)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'role']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['bio', 'location', 'skills', 'company']