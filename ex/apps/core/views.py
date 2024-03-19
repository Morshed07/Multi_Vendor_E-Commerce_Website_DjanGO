from django.shortcuts import render, HttpResponse

from django.views.generic import (
    TemplateView,
    View
)

# class HomeView(TemplateView):
#     template_name = 'index.html'

class HomeView(TemplateView):
    template_name = "home.html"