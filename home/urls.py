from django.urls import path
from .views import *
from products.views import viewcart,pluscart,minuscart,removecart,checkout,placeorder,review_question,review_rating,addtowishlist,wishlist,orders,cancelorder,orderreturn,orderreplace,removewishlist,prebook,addtobag

urlpatterns = [
    path('', index , name="index"),
    path('men/', men , name="man"),
    path('women/', women , name="woman"),
    path('product-list/', productlistAjax),
    path('search-product/', searchproduct , name="searchproduct"),
    path('search-product/<slug:data>', searchproduct , name="searchproductdata"),
    path('add-to-bag/', addtobag , name="addtobag"), 
    path('preebook/', prebook), 
    # path('get_cart_items_count/', get_cart_items_count, name='get_cart_items_count'),
    path('cart/', viewcart , name="cart"), 
    path('pluscart/', pluscart), 
    path('minuscart/', minuscart), 
    path('removecart/', removecart), 
    path('checkout/', checkout, name="checkout"),  
    path('place-order/', placeorder, name="placeorder"), 
    path('my-order/', orders, name="order"),     
    path('question/', review_question, name="question"), 
    path('review/', review_rating, name="rating"), 
    path('addtowishlist/', addtowishlist),  
    path('removewishlist/', removewishlist), 
    path('wishlist/', wishlist, name="wishlist"), 
    path('cancel/', cancelorder, name="cancel"),
    path('return/', orderreturn, name="return"),
    path('replace/', orderreplace, name="replace"),
]
