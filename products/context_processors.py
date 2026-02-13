from .views import cart_items_count

def cart_items_count_context(request):
    return cart_items_count(request)