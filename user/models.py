from django.db import models

from product.models import Product

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=100)
    phone_no = models.CharField(max_length=10)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    address = models.TextField()
    
    def __str__(self):
        return self.name
    
class BestDeal(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    def __str__(self):
        return self.product.name