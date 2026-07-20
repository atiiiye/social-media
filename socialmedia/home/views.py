from django.shortcuts import render
from django.views import View
from django.views.generic import TemplateView


class HomeView(View):
    def get(self, request):
        return render(request,'home/index.html')


class AboutView(TemplateView):
    template_name = 'home/about.html'

    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['user']=self.request.user.username
        return context