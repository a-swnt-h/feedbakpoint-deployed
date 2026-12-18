from django import forms
from .models import Feedback
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class FeedbackForm(forms.ModelForm):
    
    class Meta:
        model=Feedback
        fields=['category','product','description','rating']

        widgets = {
    'product': forms.TextInput(attrs={
        'placeholder': 'Enter product name'
    }),
    'description': forms.Textarea(attrs={
        'placeholder': 'Write your feedback here...',
        'rows': 5
    }),
}

class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']