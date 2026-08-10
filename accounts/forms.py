from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import UserProfile


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, label='Ism')
    last_name = forms.CharField(max_length=100, label='Familiya', required=False)
    email = forms.EmailField(label='Email')
    phone = forms.CharField(max_length=20, label='Telefon', required=False)
    location = forms.CharField(max_length=200, label='Joylashuv', required=False)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name not in ('password1', 'password2'):
                field.widget.attrs['class'] = 'form-control'
            else:
                field.widget.attrs['class'] = 'form-control'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data.get('last_name', '')
        if commit:
            user.save()
            user.profile.phone = self.cleaned_data.get('phone', '')
            user.profile.location = self.cleaned_data.get('location', '')
            user.profile.save()
        return user


class ProfileEditForm(forms.ModelForm):
    first_name = forms.CharField(max_length=100, label='Ism')
    last_name = forms.CharField(max_length=100, label='Familiya', required=False)
    email = forms.EmailField(label='Email')

    class Meta:
        model = UserProfile
        fields = ['avatar', 'location', 'phone', 'about']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user')
        super().__init__(*args, **kwargs)
        self.fields['first_name'].initial = self.user.first_name
        self.fields['last_name'].initial = self.user.last_name
        self.fields['email'].initial = self.user.email

    def save(self, commit=True):
        profile = super().save(commit=False)
        self.user.first_name = self.cleaned_data['first_name']
        self.user.last_name = self.cleaned_data.get('last_name', '')
        self.user.email = self.cleaned_data['email']
        if commit:
            self.user.save()
            profile.save()
        return profile
