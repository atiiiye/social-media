from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from .forms import UserRegisterForm, UserLoginForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .models import Relation


class UserRegisterView(View):
    template_name = 'account/register.html'
    form_class = UserRegisterForm

    def setup(self, request, *args, **kwargs):
        self.next = request.GET.get("next")
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home-page:home")
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            User.objects.create_user(username=cd['username'], email=cd['email'], password=cd['password'])
            messages.success(request, 'your register be successfully', "success")
            if self.next:
                return redirect(self.next)
            return redirect("home-page:home")
        return render(request, self.template_name, {"form": form})


class UserLoginView(View):
    template_name = 'account/login.html'
    form_class = UserLoginForm

    def setup(self, request, *args, **kwargs):
        self.next = request.GET.get("next")
        return super().setup(request, *args, **kwargs)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("home-page:home")
        return super().dispatch(request, *args, **kwargs)

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            user = authenticate(request, username=cd['email'], password=cd['password'])
            if user is not None:
                login(request, user)
                messages.success(request, "You logged in successfully", "success")
                if self.next:
                    return redirect(self.next)
                return redirect('home-page:home')
            messages.error(request, "username or password is wrong", "danger")

        return render(request, self.template_name, {"form": form})


class UserLogoutView(LoginRequiredMixin, View):
    def get(self, request):
        logout(request)
        messages.info(request, "logged out successfully", "info")
        return redirect("home-page:home")


class UserProfileView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user = get_object_or_404(User, pk=user_id)
        # posts=Post.objects.filter(author=user)
        posts = user.posts.all()  # with related-name
        is_following= False
        relation = Relation.objects.filter(from_user=request.user, to_user=user)
        if relation.exists():
            is_following= True
        return render(request, 'account/profile.html', {"user": user, "posts": posts, "is_following":is_following})


class UserFollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user= User.objects.get(id= user_id)
        relation= Relation.objects.filter(from_user=request.user, to_user= user).exists()
        if relation:
            messages.warning(request, f'You already following {user.username}',"warning")
        else:
            Relation.objects.create(from_user=request.user, to_user=user)
            messages.success(request,f"You followed {user.username}", "success")
        return redirect("account:user_profile", user_id)

class UserUnfollowView(LoginRequiredMixin, View):
    def get(self, request, user_id):
        user= User.objects.get(id= user_id)
        relation = Relation.objects.filter(from_user=request.user, to_user=user)
        if relation.exists():
            relation.delete()
            messages.success(request,f"You unfollowed {user.username}", "success")
        else:
            messages.warning(request, f'You are not following {user.username}',"warning")


        return redirect("account:user_profile", user_id)
