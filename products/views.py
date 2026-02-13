from django.shortcuts import render,redirect
from products.models import *
from django.db.models import Q, Avg
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse,HttpResponseRedirect
from django.conf import settings

def get_products(request , data=None):    
    if data !=None:
        product = Product.objects.get(slug =data)
        review = ProductReview.objects.filter(product=product)
        avg_rating = ProductReview.objects.filter(product=product).aggregate(rating=Avg('rating'))
        question = ProductQuestion.objects.filter(product=product)
        context = {'product' : product, 'review' : review, 'avg_review' : avg_rating, 'question':question}
        if request.GET.get('size'):
            size = request.GET.get('size')
            price = product.get_product_price_by_price(size)
            context['selected_size'] = size
            context['updated_price'] = price  
    return render(request , 'product/products.html' , context=context)    
    
@login_required(login_url='/accounts')
def addtobag(request): 
    if request.user.is_authenticated:
        if request.method == 'POST':
            product_id = request.POST.get('prod_id')
            product_size = request.POST.get('prod_size')
            product_check = Product.objects.get(uid=product_id)
            if product_check:
                if product_size:     
                    size_check = SizeVariant.objects.get(size_name=product_size)
                    if(Cart.objects.filter(user=request.user, product=product_check, size_name=size_check.sign)):
                        messages.warning(request, "Product already in cart")
                        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
                    else: 
                        prod_qty = int(request.POST.get('quantity'))
                        if size_check.quantity >= prod_qty:
                            product_price = request.POST.get('prod_price')
                            if size_check:
                                ncart=Cart.objects.create(user=request.user,product=product_check,product_qty=prod_qty,size=size_check.uid,size_name=size_check.sign,price=product_price)
                                ncart.save()
                                messages.warning(request, "Item added successfully.")
                                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
                            else:
                                messages.warning(request, "Select a perfect size for you.")
                                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
                        else:
                            messages.warning(request, "Only " + str(size_check.quantity) +" pieces availible.")
                            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
                else:
                    messages.warning(request, "Select a perfect size for you.")
                    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
            else:
                return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
    return redirect(request.META['HTTP_REFERER']) 

def cart_items_count(request):

    if request.user.is_authenticated:
        cart_items_count = Cart.objects.filter(user=request.user).count()
        wishlist_items_count = Wishlist.objects.filter(user=request.user).count()
    else:
        cart_items_count = 0
        wishlist_items_count = 0

    return {'cart_items_count': cart_items_count , 'wishlist_items_count': wishlist_items_count}

# def get_cart_items_count(request):
#     if request.user.is_authenticated:
#         cart_items_count = Cart.objects.filter(user=request.user).count()
#     else:
#         cart_items_count = 0

#     return JsonResponse({'cart_items_count': cart_items_count})

@login_required(login_url='/accounts') # verified
def viewcart(request):
    if request.user.is_authenticated:
        user = request.user
        cart = Cart.objects.filter(user=user)
        amount = 0.0   
        cart_product = [p for p in Cart.objects.all() if p.user ==user]
        if cart_product:
            for p in cart_product:
                tempamount = (p.product_qty * p.price)
                amount += tempamount
    return render(request, 'cart/cart.html', {'cart':cart , 'amount':amount})     

def pluscart(request):  #verified
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        c = Cart.objects.get(Q(uid=prod_id) & Q(user=request.user))
        size_check = SizeVariant.objects.get(uid=c.size)
        if size_check.quantity > c.product_qty:
            c.product_qty+=1
        c.save()
        amount = 0.0
        cart_product=[p for p in Cart.objects.all() if p.user == request.user]
        for p in cart_product:
            tempamount = (p.product_qty * p.price)
            amount += tempamount
            

        data={
            'quantity':c.product_qty,
            'amount':amount,
            'totalamount':amount
        }
        return JsonResponse(data)
    
def minuscart(request):  #verified
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        c = Cart.objects.get(Q(uid=prod_id) & Q(user=request.user))
        if c.product_qty>1:
            c.product_qty-=1
        c.save()
        amount = 0.0
        cart_product=[p for p in Cart.objects.all() if p.user == request.user]
        for p in cart_product:
            tempamount = (p.product_qty * p.price)
            amount += tempamount
            

        data={
            'quantity':c.product_qty,
            'amount':amount,
            'totalamount':amount
        }
        return JsonResponse(data)
  
def removecart(request):  #verified
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        c = Cart.objects.get(Q(uid=prod_id) & Q(user=request.user))
        c.delete()
        amount = 0.0
        cart_product=[p for p in Cart.objects.all() if p.user == request.user]
        for p in cart_product:
            tempamount = (p.product_qty * p.price)
            amount += tempamount
            

        data={
            'amount':amount,
            'totalamount':amount
        }
        return JsonResponse(data)
    
def checkout(request):
    user = request.user
    cart_items = Cart.objects.filter(user=user)
    amount = 0.0
    totalamount = 0.0
    cart_product=[p for p in Cart.objects.all() if p.user == request.user]
    if cart_product:
        for p in cart_product:
            tempamount = (p.product_qty * p.price)
            amount += tempamount
            totalamount = amount

    userprofile = Profile.objects.filter(user = request.user).first()
    
    return render(request, 'cart/checkout.html' , { 'totalamount':totalamount , 'amount':amount, 'cart_items':cart_items , 'profile':userprofile})
    
def placeorder(request):
    if request.method == 'POST':
        if not Profile.objects.filter(user = request.user):
            userprofile = Profile()
            userprofile.user = request.user
            userprofile.state = request.POST.get('state')
            userprofile.city = request.POST.get('city')
            userprofile.country = request.POST.get('country')
            userprofile.zipcode = request.POST.get('zipcode')
            userprofile.locality = request.POST.get('locality')
            userprofile.phone = request.POST.get('phone')
            userprofile.save()

        neworder = Customer()
        neworder.user = request.user
        neworder.name = request.POST.get('name')
        neworder.state = request.POST.get('state')
        neworder.city = request.POST.get('city')
        neworder.country = request.POST.get('country')
        neworder.zipcode = request.POST.get('zipcode')
        neworder.locality = request.POST.get('locality')
        neworder.phone = request.POST.get('phone')
        neworder.payment_id = request.POST.get('payment_id')
        neworder.payment_mode = request.POST.get('payment_mode')
        cart = Cart.objects.filter(user = request.user)
        cart_total_price = 0
        for item in cart:
            cart_total_price = cart_total_price + item.price * item.product_qty
            if cart_total_price <= 500:
                item_total_price = cart_total_price + 39
                neworder.total_price = item_total_price
            else:
                neworder.total_price = cart_total_price
        neworder.save()
        neworderitems = Cart.objects.filter(user=request.user)
        for item in neworderitems:
            OrderItem.objects.create(
                user=request.user,
                order=neworder,
                product = item.product,
                price = item.price,
                quantity = item.product_qty,
                size = item.size_name,                
            )
            sizeid = SizeVariant.objects.filter(uid = item.size).first()
            sizeid.quantity = sizeid.quantity - item.product_qty
            sizeid.save()
        Cart.objects.filter(user=request.user).delete()
        return redirect('/my-order')

@login_required(login_url='/accounts')
def orders(request):
    orders = OrderItem.objects.filter(user=request.user)
    return render(request, 'home/order.html' , {'order':orders})     

def review_question(request):
    if request.method == "GET":
        prod_id = request.GET.get('product_id')
        product = Product.objects.get(uid = prod_id)
        email = request.GET.get('email')
        comment = request.GET.get('comment')
        ProductQuestion(user=request.user, product=product, email=email, question=comment).save()
        return redirect(request.META['HTTP_REFERER'])

def review_rating(request):
    if request.method == "GET":
        prod_id = request.GET.get('product_id')
        product = Product.objects.get(uid = prod_id)
        email = request.GET.get('email')
        title = request.GET.get('title')
        rating = request.GET.get('rating')
        comment = request.GET.get('comment')
        ProductReview(user=request.user, product=product, email=email, title=title, review_text=comment, rating=rating).save()
        return redirect(request.META['HTTP_REFERER'])

@login_required(login_url='/accounts')
def addtowishlist(request):
    if request.method == "GET":
        if request.user.is_authenticated:
            prod_id = request.GET.get('product_id')
            product = Product.objects.get(uid = prod_id)
            if(product):
                if(Wishlist.objects.filter(user=request.user, product=product)):
                        return redirect(request.META['HTTP_REFERER'])
                else:
                    Wishlist(user=request.user, product=product).save()
                    return redirect(request.META['HTTP_REFERER']) 
 
@login_required(login_url='/accounts')               
def wishlist(request):
    if request.user.is_authenticated:
        wishlist = Wishlist.objects.filter(user = request.user)
        context = {'wishlist': wishlist}
        return render(request,'product/wishlist.html' , context )

@login_required(login_url='/accounts')
def prebook(request):
    if request.method == "GET":
        if request.user.is_authenticated:
            prod_id = request.GET.get('prod_id')
            product = Product.objects.get(uid = prod_id)
            if(product):
                    Prebook(user=request.user, product=product).save()
                    messages.warning(request, "Hurry! We shall contact you in hurry.")
                    return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

def removewishlist(request): 
    if request.method == 'GET':
        prod_id = request.GET['prod_id']
        c = Wishlist.objects.get(Q(uid=prod_id) & Q(user=request.user))
        c.delete()          
        return redirect(request.META['HTTP_REFERER']) 
                
def cancelorder(request):
    if request.method == "GET":
        cancel_id = request.GET.get('cancel_id')
        product = OrderItem.objects.get(uid = cancel_id)
        reason = request.GET.get('reason')
        comment = request.GET.get('comment')
        product.status="Canceled"
        product.reason = reason
        product.reason_description = comment
        product.save()
        messages.warning(request, "Your order is cancelled.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
    
def orderreturn(request):
    if request.method == "GET":
        return_id = request.GET.get('return_id')
        product = OrderItem.objects.get(uid = return_id)
        reason = request.GET.get('reason')
        comment = request.GET.get('comment')
        product.status="Return order accepted"
        product.is_return = False
        product.reason = reason
        product.reason_description = comment
        product.save()
        messages.warning(request, "Your return request is accepted.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

def orderreplace(request):
    if request.method == "GET":
        replace_id = request.GET.get('replace_name')
        product = OrderItem.objects.get(uid = replace_id)
        reason = request.GET.get('reason')
        comment = request.GET.get('comment')
        product.status="Replace order accepted"
        product.is_replacement = False
        product.reason = reason
        product.reason_description = comment
        product.save()
        messages.warning(request, "Your replace request is accepted.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
