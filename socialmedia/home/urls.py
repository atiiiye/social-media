from django.urls import path
from . import views

app_name="home_page"
urlpatterns =[
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
]