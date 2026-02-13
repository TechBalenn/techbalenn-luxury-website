from django.contrib import admin
from .models import *

admin.site.register(Banner)
admin.site.register(Sizeguide)
admin.site.register(SocialMedia)
admin.site.register(ProductQuestion)

admin.site.register(Category)
admin.site.register(Color)

class ProductimageAdmin(admin.StackedInline):
    model =Productimage

class ProductAdmin(admin.ModelAdmin):
    list_display = ['uid' , 'slug', 'product_name' , 'price' , 'category', 'tag']
    search_fields = ['uid' , 'product_name' , 'tag']
    list_editable = ['tag']
    inlines = [ProductimageAdmin]

@admin.register(ColorVariant)
class ColorVariantAdmin(admin.ModelAdmin):
    list_display = ['color_code' , 'product_slug']
    model = ColorVariant

@admin.register(SizeVariant)
class SizeVariantAdmin(admin.ModelAdmin):
    list_display = ['uid' , 'size_name' , 'sign', 'price' , 'quantity']
    search_fields = ['uid' , 'size_name' , 'sign']
    list_editable = ['quantity']
    model = SizeVariant

admin.site.register(Product ,ProductAdmin)

admin.site.register(Productimage)

@admin.register(Cart)
class Cartadmin(admin.ModelAdmin):
    list_display = ['uid','user', 'product', 'product_qty']
    model = Cart

@admin.register(OrderItem)
class orderadmin(admin.ModelAdmin):
    list_display = ['uid','product', 'is_return', 'is_replacement', 'status' ,'order']
    search_fields = ['is_return' , 'is_replacement', 'user' , 'status']
    list_editable = ['is_return' , 'is_replacement' ,'status']
    model = OrderItem

class OrderInlineAdmin(admin.StackedInline):
    model = OrderItem

@admin.register(Customer)
class CustomerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'zipcode', 'state', 'city']
    search_fields = ['fname' , 'zipcode', 'state', 'city']
    inlines = [OrderInlineAdmin]

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user' , 'zipcode'] 
    model = Profile

@admin.register(ProductReview)
class Review(admin.ModelAdmin):
    list_display = ['user' ,'rating', 'product', 'created_at']
    model = Profile

@admin.register(Wishlist)
class Wishlist(admin.ModelAdmin):
    list_display = ['user' , 'uid', 'product']
    model = Wishlist

@admin.register(Prebook)
class Prebook(admin.ModelAdmin):
    list_display = ['user' , 'uid', 'product']
    model = Prebook