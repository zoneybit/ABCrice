from django.urls import path
from rice import views

urlpatterns = [
path('', views.home, name="home"),
path('products/', views.products, name="products"),
path('contact/', views.contact, name="contact"),
path('payment/', views.payment, name="payment"),
path('success/', views.success, name="success"),
]
