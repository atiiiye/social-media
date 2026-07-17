from django import forms
from .models import Post, Comment


class PostCreateUdateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('body',)


class CommentCreateForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("body",)
        labels={
            "body":"Comment"
        }
        widgets = {
            "body": forms.Textarea(attrs={"class": "form-control mt-2",
                                          "placeholder": "write your comment"})
        }
