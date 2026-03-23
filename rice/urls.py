from django.urls import path
from rice import views

urlpatterns = [
path('', views.home, name="home"),# add this line for the root URL
path('products/', views.products, name="products"),
path('contact/', views.contact, name="contact"),
path('payment/', views.payment, name="payment"),
path('success/', views.success, name="success"),
]
