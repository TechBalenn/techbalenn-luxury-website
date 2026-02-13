from django.db import models
from base.models import Basemodel
from accounts.models import User
from django.utils.text import slugify

from django.db.models.signals import pre_save
from django.dispatch import receiver
from datetime import timedelta
from django.utils import timezone

Bannerstatus = (
    ('Men_banner','Men_banner'),
    ('Women_banner','Women_banner'),
    ('Genarel_banner','Genarel_banner'),
    ('Category_Banner','Category_Banner'),
)
class Banner(Basemodel):
    img=models.ImageField(upload_to="banner_img")
    alt_text=models.CharField(max_length=300)
    target_url=models.CharField(max_length=30)
    discount = models.IntegerField()    
    status = models.CharField(max_length=150,choices=Bannerstatus)
class Sizeguide(Basemodel):
    img=models.ImageField(upload_to="size_guide")
    size_name = models.CharField(max_length=100)
    waist=models.CharField(max_length=300)
    chest=models.CharField(max_length=30)
class SocialMedia(Basemodel):
    img=models.ImageField(upload_to="size_guide")
    target_url=models.CharField(max_length=30)
class Category(Basemodel):
    category_name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True , null=True , blank=True)
    # category_image = models.ImageField(upload_to="catgories")    
    def save(self , *args , **kwargs):
        self.slug = slugify(self.category_name)
        super(Category ,self).save(*args , **kwargs)
    def __str__(self) -> str:
        return self.category_name
class Color(Basemodel):
    color_name = models.CharField(max_length=100)
    color_code = models.CharField(max_length=100 , null= True, blank=True)
    def __str__(self) -> str:
        return self.color_name     
class ColorVariant(Basemodel):
    product_slug = models.CharField(max_length=100, help_text='Restictly copy of targeted product. ')
    color_code = models.CharField(max_length=100 , null= True, blank=True)
    def __str__(self) -> str:
        return self.color_code
class SizeVariant(Basemodel):
    size_name = models.CharField(max_length=100, help_text='Do not use any special character like (!@#$%&*)')
    sign = models.CharField(max_length=50, null= True, blank=True)
    price = models.IntegerField(default=0)
    quantity = models.IntegerField()
    def __str__(self) -> str:
        return self.size_name
TAG_CHOICES=(
    ('Genaral','Genaral'),
    ('New_Arrival','New_Arrival'),
    ('Trending','Trending'),
    ('Sale','Sale'),
)
GENDER_CHOICES=(
    ('Boy','Boy'),
    ('Girl','Girl'),
    ('Boy_and_Girl','Boy_and_Girl'),
)
class Product(Basemodel):
    product_name = models.CharField(max_length=100 , unique=True)
    slug = models.SlugField(unique=True , null=True , blank=True)
    category = models.ForeignKey(Category , on_delete=models.SET_NULL , null=True, related_name="products")
    colour = models.ForeignKey(Color , on_delete=models.SET_NULL , null=True, related_name="colour")
    price = models.PositiveIntegerField()
    active_status = models.BooleanField(default=True)
    before_discounted_price = models.PositiveIntegerField()
    discount = models.PositiveIntegerField()
    tag=models.CharField(choices=TAG_CHOICES,max_length=50)
    gender=models.CharField(choices=GENDER_CHOICES,max_length=50)
    product_description = models.TextField()
    color_variant = models.ManyToManyField(ColorVariant , blank= True)
    size_variant = models.ManyToManyField(SizeVariant ,blank= True)
    
    def save(self , *args , **kwargs):
        self.slug = slugify(self.product_name)
        super(Product ,self).save(*args , **kwargs)

    def __str__(self) -> str:
        return self.product_name    
    
    def get_product_price_by_price(self ,size):
        return self.price + SizeVariant.objects.get(size_name = size).price
    
class Productimage(Basemodel):
    product = models.ForeignKey(Product , on_delete=models.CASCADE , related_name="product_images")
    image = models.ImageField(upload_to="product")
class Cart(Basemodel):
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    product_qty = models.IntegerField(default=1)
    size = models.CharField(max_length=30)
    size_name = models.CharField(max_length=10 ,null=True)
    price = models.PositiveIntegerField(null=True)
class Customer(Basemodel):
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    name=models.CharField(max_length=200 , null=False)
    locality=models.CharField(max_length=200)
    city=models.CharField(max_length=50)
    country=models.CharField(max_length=50)
    zipcode=models.IntegerField()
    state=models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    total_price = models.FloatField(null=False)
    payment_id = models.CharField(max_length=300, null=True, blank=True)
    payment_mode = models.CharField(max_length=300, null=True, blank=True)
class OrderItem(Basemodel):
    order = models.ForeignKey(Customer, on_delete=models.CASCADE)
    product= models.ForeignKey(Product, on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    price = models.FloatField(null=False)
    quantity = models.IntegerField(null=False)
    size = models.CharField(max_length=50)
    is_return = models.BooleanField(default=False)  
    is_replacement = models.BooleanField(default=False)  
    orderstatus = (
        ('Accepted','Accepted'),
        ('Out for Shipping','Out for Shipping'),
        ('Delivered','Delivered'),
        ('Canceled','Canceled'),
        ('Return order accepted','Return order accepted'),
        ('Returned','Returned'),
        ('Replace order accepted','Replace order accepted'),
        ('replaced','replaced'),
    )
    status = models.CharField(max_length=150,choices=orderstatus, default='Accepted')
    reason = models.TextField(max_length=50, null=True,blank=True)
    reason_description = models.TextField(null=True,blank=True)

@receiver(pre_save, sender=OrderItem)
def update_boolean_field(sender, instance, **kwargs):
    if instance.created_at:
        time_difference = timezone.now() - instance.created_at
        if time_difference >= timedelta(days=1):
            instance.is_return = False

class Profile(Basemodel):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    locality=models.CharField(max_length=200)
    city=models.CharField(max_length=50)
    country=models.CharField(max_length=50)
    zipcode=models.IntegerField()
    state=models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    def __str__(self):
        return self.user.first_name    
class ProductReview(Basemodel):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    email=models.CharField(max_length=50, null=True)
    title=models.CharField(max_length=20)
    review_text = models.TextField()
    rating = models.IntegerField(default=3, null=True)
class ProductQuestion(Basemodel):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    email=models.CharField(max_length=50)
    question= models.TextField()
    answer = models.TextField(null=True)
class Wishlist(Basemodel):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
class Prebook(Basemodel):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
