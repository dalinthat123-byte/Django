from django.urls import path
from . import views

urlpatterns = [
    path('category/', views.category),
    path('list/', views.category_list),
    path('product/', views.product)
]