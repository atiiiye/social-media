from django import forms
from .models import Post

class PostCreateUdateForm(forms.ModelForm):
    class Meta:
        model=Post
        fields=('body',)