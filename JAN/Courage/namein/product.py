from django.db import models


class Product(models.Model):
    title = models.CharField(max_length=100)
    brand = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    avail = models.BooleanField()

    rating = models.IntegerField()

    img = models.CharField(max_length=100)

    def __str__(self):
        return self.title