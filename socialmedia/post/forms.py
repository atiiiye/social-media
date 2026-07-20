from django import forms
from .models import Post, Comment


class PostCreateUdateForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('body',)
        widgets = {
            "body": forms.Textarea(attrs={
                "class": "form-control mt-2",
            })
        }


class CommentCreateForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("body",)
        labels = {"body": "Comment"}
        widgets = {
            "body": forms.Textarea(attrs={
                "class": "form-control mt-2",
                "placeholder": "write your comment"})
        }


class CommentReplyForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("body",)
        labels = {"body": "Reply"}
        widgets = {
            "body": forms.Textarea(attrs={
                "class": "form-control form-control-sm mt-2",
                "placeholder": "write your reply for this comment"})}


class PostSearchForm(forms.Form):
    search = forms.CharField(label="",widget=forms.TextInput(attrs={'class': "form-control",
                                                           "placeholder": "search your post"}))
