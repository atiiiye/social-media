from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.decorators import method_decorator
from django.utils.text import slugify
from django.views import View

from .models import Post
from django.contrib import messages
from .forms import PostCreateUdateForm, CommentCreateForm


class PostsView(View):
    def get(self, request):
        posts = Post.objects.all()
        return render(request, 'post/posts.html', {"posts": posts})


class PostDetailView(View):
    form_class = CommentCreateForm

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, id=kwargs['post_id'], slug=kwargs['post_slug'])
        return super().setup(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        post = self.post_instance
        comments = post.pcomments.filter(is_reply=False)
        return render(request, 'post/detail.html', {
            "post": post,
            "comments": comments,
            "form": self.form_class})

    @method_decorator(login_required)
    def post(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(request.POST)
        if form.is_valid():
            new_comment = form.save(commit=False)
            new_comment.user = request.user
            new_comment.post = post
            new_comment.save()
            messages.success(request, 'Comment saved successfully', 'success')
            return redirect("post:detail", post.id, post.slug)


class PostDeleteView(View):
    def get(self, request, *args, **kwargs):
        post = get_object_or_404(Post, id=kwargs['post_id'])
        if request.user.id == post.author.id:
            post.delete()
            messages.success(request, 'post delete successfully', 'success')
        else:
            messages.error(request, "you can\'t delete this post", "danger")
        return redirect("home-page:home")


class PostUpdateView(LoginRequiredMixin, View):
    form_class = PostCreateUdateForm

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, pk=kwargs['post_id'])
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        post = self.post_instance
        if not request.user.id == post.author.id:
            messages.error(request, "you can\'t update this post", 'danger')
            return redirect("home-page:home")
        return super().dispatch(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(instance=post)
        return render(request, 'post/update.html', {"form": form})

    def post(self, request, *args, **kwargs):
        post = self.post_instance
        form = self.form_class(request.POST, instance=post)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.slug = slugify(form.cleaned_data['body'][:30])
            new_post.save()
            messages.success(request, 'post update successfully', 'success')
            return redirect('post:detail', new_post.id, new_post.slug)


class PostCreateView(LoginRequiredMixin, View):
    form_class = PostCreateUdateForm

    def get(self, request):
        form = self.form_class()
        return render(request, "post/create.html", {"form": form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            new_post = form.save(commit=False)
            new_post.slug = slugify(form.cleaned_data['body'])
            new_post.author = request.user
            new_post.save()
            messages.success(request, 'post create successfully', 'success')
            return redirect("post:detail", new_post.id, new_post.slug)
