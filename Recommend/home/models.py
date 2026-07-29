from django.db import models

# Create your models here.


class Product(models.Model):
     name = models.Felids(max_length=100)
     product_image = models.URLFeild()
     description = models.TextField()
     category =  models.CharFeild(max_length=100)
     price = models.FloatField()

