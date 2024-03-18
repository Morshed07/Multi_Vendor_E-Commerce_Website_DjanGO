import requests 

from django.utils.text import slugify

from django.core.management import BaseCommand

from apps.category.models import Sub_Category
from apps.product.models import Product

class Command(BaseCommand):
    def handle(self, *args, **options):
        response = requests.get('https://fakestoreapi.com/products').json()

        for product in response:
            category, _ = Sub_Category.objects.get_or_create(
                title = product['category'],
                slug= slugify(product['category']),
                is_featured = True
            )
            Product.objects.create(
                category = category,
                title = product['title'],
                slug=slugify(product['title']),
                price = product['price'],
                thumbnail = product['image'],
                description = product['description']
            )