from django.shortcuts import render
from .models import Food, Product

def category(request):
    foods = Food.objects.all()
    context = {'foods': foods}
    return render(request, 'category.html', context)

def category_list(request):
    foods = Food.objects.all()
    context = {'foods': foods}
    return render(request, 'list.html', context)

def product(request):
    products = Product.objects.all()
    context = {'products': products}
    return render(request, 'product.html', context)