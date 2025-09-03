from django.db import models
import datetime
from django.contrib.auth.models import User
from django.db.models.signals import post_save

# Categories of Products
class Category(models.Model):
    name = models.CharField(max_length=50)


    def __str__(self):
        return self.name


    #@daverobb2011
    class Meta:
        verbose_name_plural = 'categories'


# Create a user Profile by default when user signs up
def create_profile(sender, instance, created, **kwargs):
    if created:
        user_profile = Profile(user=instance)
        user_profile.save()


# Automate the profile thing
post_save.connect(create_profile, sender=User)


# All of our Products
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0, decimal_places=2, max_digits=10)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.CharField(max_length=250, default='', blank=True, null=True)
    more_info = models.TextField(max_length=1000, default='', blank=True, null=True)
    image = models.ImageField(upload_to='uploads/product/')
    # Add Sale Stuff
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, decimal_places=2, max_digits=10)
   
    def __str__(self):
        return self.name
