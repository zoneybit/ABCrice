from django.shortcuts import render

# Create your views here.
import requests
from django.conf import settings
from django.shortcuts import render, redirect
from .models import Product


def home(request):

    return render(request,'home.html')


def products(request):

    items = Product.objects.all()

    return render(request,'products.html',{'items':items})


def contact(request):

    return render(request,'contact.html')


def payment(request):

    if request.method == "POST":

        email = request.POST['email']

        amount = int(request.POST['amount']) * 100

        url = "https://api.paystack.co/transaction/initialize"

        headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}"
        }

        data = {
        "email": email,
        "amount": amount
        }

        response = requests.post(url, headers=headers, data=data)

        res = response.json()

        return redirect(res["data"]["authorization_url"])

    return render(request,'payment.html')


def success(request):

    return render(request,'success.html')
