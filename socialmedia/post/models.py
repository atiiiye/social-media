from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Post(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts")
    body = models.TextField()
    slug = models.SlugField(max_length=30)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['body', 'createdAt']

    def __str__(self):
        return f'{self.author} - {self.createdAt}'

    def get_absolute_url(self):
        return reverse("post:detail", args=(self.id, self.slug))

    def likes_count(self):
        return self.post_vote.count()

class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="ucomments")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="pcomments")
    body = models.TextField(max_length=400)
    reply = models.ForeignKey('Comment', on_delete=models.CASCADE, related_name="rcomments", blank=True, null=True)
    is_reply = models.BooleanField(default=False)
    createdAt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} had {self.body[:30]}'

class Vote(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="user_vote")
    post=models.ForeignKey(Post, on_delete=models.CASCADE,related_name="post_vote")

    def __str__(self):
        return f'{self.user} liked {self.post.slug}'
