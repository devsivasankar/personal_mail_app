from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from ckeditor.widgets import CKEditorWidget
from .models import *


class Signup_Form(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']



class Mail_Form(forms.ModelForm):
    content = forms.CharField(widget=CKEditorWidget())
    class Meta:
        model = Mail_Model
        fields = ["from_address", "to_address", "subject", "content"]