from django.db import models
class Product(models.Model):
    x =[
        ('food','food'),
        ('clothes','clothes'),
        ('electronics','electronics'),
        ('books','books'),
        ('other','other'),
    ]
    name = models.CharField(max_length=255,verbose_name='product name')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    imge = models.ImageField(upload_to='products/%y/%m/%d',blank=True, null=True)
    active = models.BooleanField(default=True)
    category=models.CharField(max_length=100,blank=True,null=True,choices=x,help_text='select a category for the product')
    date = models.DateField(blank=True,null=True)
    Time = models.TimeField(blank=True,null=True)
    #datetime = models.DateTimeField(auto_now_add=True)
    datetime = models.DateTimeField(blank=True,null=True)
    
    
    
    
    def __str__(self):
        return self.name
    #return str(self.price)
    #return str(self.description)
    
    class Mete:
        verbose__name = 'product'
        verbose__name__plural = 'products'
        ordering = ['name']
        #ordering = ['-name']
        #ordering = ['-id'] 
        #ordering = ['-price']     

class Test(models.Model):
    date = models.DateField(blank=True,null=True)
    Time = models.TimeField(blank=True,null=True)
    datetime = models.DateTimeField(blank=True,null=True)
    def __str__(self):
        return self.name
