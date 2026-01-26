from django.shortcuts import render, redirect
from django.views import View

from .models import *


class HomeView(View):
    def get(self, request):
        if request.user.is_authenticated and request.user.confirmed:
            categories = Category.objects.order_by('name')
            context = {
                'categories': categories,
            }
            return render(request, 'index.html', context)
        return render(request, 'index-unauth.html')


class CategoryDetailsView(View):
    def get(self, request, slug):
        if request.user.is_authenticated and request.user.confirmed:
            sub_categories = SubCategory.objects.filter(category__slug=slug)
            context = {
                'sub_categories': sub_categories,
            }
            return render(request, 'category-details.html', context)
        return redirect('login')


class ProductsView(View):
    def get(self, request):
        if request.user.is_authenticated and request.user.confirmed:
            products = Product.objects.all()

            context = {
                'products': products,
            }
            return render(request, 'products-grid.html', context)
        return redirect('login')
