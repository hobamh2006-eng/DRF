from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class product(models.Model):
    name = models.CharField(max_length=20 , default="")
    description = models.TextField(max_length=1000 , default="")
    price = models.DecimalField(max_digits=6 , decimal_places=2 , default=0)
    brand = models.CharField(max_length=20 , default="")
    x = [
        ('computers','computers'),
        ('laptops','laptops'),
    ]
    category = models.CharField(max_length=50 ,choices=x )
    rating = models.IntegerField(default=0)
    in_stock = models.IntegerField(default=0)
    created_At = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User,null=True,on_delete=models.SET_NULL)

    def __str__(self):
        return f"{self.name}==>{self.brand}........{self.user}"



class Review(models.Model):
    product = models.ForeignKey(product , null=True , on_delete=models.CASCADE)
    comment = models.TextField(max_length=1000 , default="")
    created_At = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User,null=True,on_delete=models.SET_NULL)
    rating = models.DecimalField(max_digits=2 , decimal_places=1 ,default=0)

    def __str__(self):
        return f"{self.comment}==>{self.user}"