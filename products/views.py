from django.shortcuts import render
from .models import Product
def product(request):
    return render(request, 'products/product.html')

def products(request):
    return render(request, 'products/products.html', {'products':Product.objects.all()})


#def  products(request):
    # pro=Product.objects.all()
    #x = {'products':pro.all().filter(price=100)}
    #x = {'products':pro.all().order_by(-price)}
    #x = {'products':pro.all().exclude(price=100)}
    #x = {'products':pro.all().filter(price__exact=100)}
    #x = {'products':pro.all().filter(name__contains='m')}
    #x = {'products':pro.all().filter(price__in=[100,200,1000])}
    #x = {'products':pro.all().filter(price__range=[100,10000000])}
    # return render(request, 'products/products.html',x )


