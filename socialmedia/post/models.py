from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Post(models.Model):
    author=models.ForeignKey(User,on_delete=models.CASCADE,related_name="posts")
    body=models.TextField()
    slug=models.SlugField(max_length=30)
    createdAt=models.DateTimeField(auto_now_add=True)
    updatedAt=models.DateTimeField(auto_now=True)

    class Meta:
        ordering=['body', 'createdAt']

    def __str__(self):
        return f'{self.author} - {self.createdAt}'

    def get_absolute_url(self):
        return reverse("post:detail", args=(self.id, self.slug))

