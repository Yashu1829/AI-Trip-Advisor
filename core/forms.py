from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import TripPlan, TripPreference

class CustomUserCreationForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Username'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Password'})
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm Password'})
    )

    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')

class TripPlanForm(forms.ModelForm):
    class Meta:
        model = TripPlan
        fields = ['destination', 'start_date', 'end_date']
        widgets = {
            'destination': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter destination'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

class TripPreferenceForm(forms.ModelForm):
    class Meta:
        model = TripPreference
        fields = ['budget', 'preferred_travel_time', 'max_layovers', 'accommodation_type', 'transportation_preference']
        widgets = {
            'budget': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your budget',
                'min': '0',
                'step': '100'
            }),
            'preferred_travel_time': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select preferred travel time'
            }),
            'max_layovers': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter maximum layovers',
                'min': '0',
                'max': '5'
            }),
            'accommodation_type': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select accommodation type'
            }),
            'transportation_preference': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Select transportation preference'
            }),
        } 