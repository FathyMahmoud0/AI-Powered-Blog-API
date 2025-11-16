from django.forms import forms
from .models import Post

class Create(forms.Form):
    class Meta:
        model = Post
        fields = ['title' , 'auther' , 'content']