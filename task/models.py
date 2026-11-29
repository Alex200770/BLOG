from django.db import models

class Book(models.Model):

    title = models.CharField(max_length=225)
    author = models.CharField(max_length=225)
    price = models.DecimalField(max_digits=10, decimal_places=3)
    publish_date = models.DateTimeField(null=True)


