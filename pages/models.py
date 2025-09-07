from django.db import models

# Create your models here.
class Car (models.Model):
    name=models.CharField(max_length=100)
    brand=models.CharField(max_length=100)
    year=models.IntegerField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    description=models.TextField()
    imge=models.ImageField(upload_to='car_images/%y/%m/%d', null=True, blank=True)
    active=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)