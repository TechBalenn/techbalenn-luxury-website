from django.shortcuts import render,redirect
from products.models import Product, Category,Banner,SocialMedia,Sizeguide,Color
from django.http import JsonResponse
from django.db.models import Q

def index(request):
    banners=Banner.objects.filter(status= 'Genarel_banner')
    sizeguide = Sizeguide.objects.all()
    socialMedia = SocialMedia.objects.all()
    category = Category.objects.all()
    products1 = Product.objects.filter(tag= 'New_Arrival')
    products2 = Product.objects.filter(tag= 'Trending')
    return render(request , 'home/index.html' , {'new_arrival':products1 , 'trending':products2 , 'category':category , 'banner':banners , 'sizeguide':sizeguide , 'socialmedia':socialMedia})

def men(request):
    product=Product.objects.filter(gender__contains ='Boy')
    category = Category.objects.all()
    color = Color.objects.all()
    catid = request.GET.get('categories', "")     
    colour = request.GET.get('colour', "") 
    if catid:
        cat = Category.objects.filter(uid=catid)
        print(cat)
        product = Product.objects.filter(Q(gender__contains ='Boy') & Q(category=cat))
    if colour:
        product = Product.objects.filter(colour=colour)

    context = {
            'products': product,
            'category': category,
            'color' : color,
    }
    return render(request , 'home/mens.html' , context)

def women(request):
    product=Product.objects.filter(gender__contains ='Girl')
    category = Category.objects.all()
    color = Color.objects.all()
    catid = request.GET.get('categories', "")     
    colour = request.GET.get('colour', "") 
    if catid:
        cat = Category.objects.filter(uid=catid)
        print(cat)
        product = Product.objects.filter(Q(gender__contains ='Girl') & Q(category=cat))
    if colour:
        product = Product.objects.filter(colour=colour)

    context = {
            'products': product,
            'category': category,
            'color' : color,
    }
    return render(request , 'home/womens.html' , context)

def productlistAjax(request):
    products = Product.objects.all().values_list('product_name' , flat=True)
    productsList = list(products)    
    return JsonResponse(productsList , safe=False)

def searchproduct(request):     
    searchedterm = request.GET.get('productsearch', "")
    category = Category.objects.all()
    color = Color.objects.all()
    catid = request.GET.get('categories', "") 
    colour = request.GET.get('colour', "") 
    if catid:
        product = Product.objects.filter(category=catid)
    elif colour:
        product = Product.objects.filter(colour=colour)
    else:
        product = Product.objects.filter(Q(product_name__contains =searchedterm) | Q(product_description__contains= searchedterm))
    context = {
            'products': product,
            'category': category,
            'color' : color,
            'searchedterm':searchedterm,
            'catid':catid
    }
    return render(request, "home/category.html",context)

