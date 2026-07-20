from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.decorators import method_decorator
from django.utils.text import slugify
from django.views import View

from .models import Post, Comment, Vote
from django.contrib import messages
from .forms import PostCreateUdateForm, CommentCreateForm, CommentReplyForm, PostSearchForm


class PostsView(View):
    form_class = PostSearchForm

    def get(self, request):
        posts = Post.objects.all()
        form=self.form_class
        if request.GET.get("search"):
            posts= posts.filter(body__icontains=request.GET['search'])
        return render(request, 'post/posts.html', {"posts": posts, "form":form})

    def options(self, request, *args, **kwargs):
        response= super().options(request, *args,**kwargs)
        response.headers['host']='localhost'
        response.headers['user']=request.user
        return response

    def http_method_not_allowed(self, request, *args, **kwargs):
        super().http_method_not_allowed(request, *args, **kwargs)
        return render(request, 'method_not_allowed.html')


class PostDetailView(View):
    form_class = CommentCreateForm
    form_class_reply = CommentReplyForm

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, id=kwargs['post_id'], slug=kwargs['post_slug'])
        return super().setup(request, *args, **kwargs)

    def get(self, request, *args, **kwargs):
        post = self.post_instance
        comments = post.pcomments.filter(is_reply=False)
        is_liked = Vote.objects.filter(post=post, user=request.user).exists()

        return render(request, 'post/detail.html', {
            "post": post,
            "comments": comments,
            "form": self.form_class,
            "reply_form": self.form_class_reply,
            "is_liked": is_liked
        })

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
        return redirect("home_page:home")


class PostUpdateView(LoginRequiredMixin, View):
    form_class = PostCreateUdateForm

    def setup(self, request, *args, **kwargs):
        self.post_instance = get_object_or_404(Post, pk=kwargs['post_id'])
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        post = self.post_instance
        if not request.user.id == post.author.id:
            messages.error(request, "you can\'t update this post", 'danger')
            return redirect("home_page:home")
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


class PostAddReplyView(LoginRequiredMixin, View):
    form_class = CommentReplyForm

    def post(self, request, *args, **kwargs):
        post = get_object_or_404(Post, id=kwargs['post_id'])
        comment = get_object_or_404(Comment, id=kwargs['comment_id'])
        form = self.form_class(request.POST)

        if form.is_valid():
            reply = form.save(commit=False)
            reply.user = request.user
            reply.post = post
            reply.reply = comment
            reply.is_reply = True
            reply.save()
            messages.success(request, "reply comment submitted", "success")
            return redirect("post:detail", post.id, post.slug)


class PostVoteView(LoginRequiredMixin, View):

    def get(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        like = Vote.objects.filter(post=post, user=request.user)
        if like.exists():
            like.delete()
        else:
            Vote.objects.create(post=post, user=request.user)
        return redirect('post:detail', post.id, post.slug)
