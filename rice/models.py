from django.db import models

# Create your models here.


class Product(models.Model):

    name = models.CharField(max_length=200)

    description = models.TextField()

    price = models.DecimalField(max_digits=10, decimal_places=2)

    image = models.ImageField(upload_to='products/')

    def __str__(self):
        return self.name


class Order(models.Model):

    name = models.CharField(max_length=200)

    email = models.EmailField()

    product = models.CharField(max_length=200)

    amount = models.IntegerField()

    paid = models.BooleanField(default=False)

    def __str__(self):
        return self.name
