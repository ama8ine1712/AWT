from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('register/', views.register, name='register'),
    path('product/<int:pk>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart, name='cart'),
    path('order/', views.place_order, name='place_order'),
    path('cart/remove/<int:pk>/', views.remove_from_cart, name='remove_from_cart'),
]
