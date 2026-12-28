from django.conf import settings
from django.core.cache import cache
from catalog.models import Product

def get_products_from_cache():
    """Возвращает список всех продуктов с низкоуровневым кэшированием."""
    if not settings.CACHE_ENABLED:
        return Product.objects.all()

    key = 'products_list'
    products = cache.get(key)
    if products is None:
        products = list(Product.objects.all())
        cache.set(key, products, 60 * 15)  # TTL: 15 минут
    return products

def get_products_by_category(category_id):
    """Возвращает список продуктов указанной категории с кэшированием по ключу category_{id}."""
    if not settings.CACHE_ENABLED:
        return Product.objects.filter(category_id=category_id)

    key = f'category_{category_id}'
    products = cache.get(key)
    if products is None:
        products = list(Product.objects.filter(category_id=category_id))
        cache.set(key, products, 60 * 15)  # TTL: 15 минут
    return products
