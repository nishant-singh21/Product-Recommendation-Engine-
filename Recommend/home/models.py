from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    price = models.FloatField()
    image = models.ImageField(upload_to='products/')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name