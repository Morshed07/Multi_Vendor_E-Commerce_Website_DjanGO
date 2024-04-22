from typing import Any
from django.shortcuts import render
from django.views.generic.detail import DetailView
from .models import *
# Create your views here.

class MinCategoryDetailView(DetailView):
    model = Main_Category
    template_name = 'main_category_details.html'
    slug_url_kwarg = 'slug'
    context_object_name = 'main_category'


class CategoryDetailView(DetailView):
    model = Sub_Category
    template_name = 'category_details.html'
    slug_url_kwarg = 'slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['products'] = self.get_object().products.all()
        return context

    