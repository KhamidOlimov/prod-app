from typing import Sequence

from django.contrib.auth.models import User
from django.core.management import BaseCommand
from django.db import transaction

from shopapp.models import Order, Product


class Command(BaseCommand):

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write("Create order with products")
        try:
            user = User.objects.get(username="john")
        except User.DoesNotExist:
            self.stderr.write(
                self.style.ERROR("User 'john' does not exist. Create the user first.")
            )
            return
        products: Sequence[Product] = Product.objects.only("id").all()
        if not products.exists():
            self.stderr.write(
                self.style.ERROR("No products found. Create products first.")
            )
            return
        order, created = Order.objects.get_or_create(
            delivery_address="ul Ivanova, dom 22, kv 8",
            promocode="promo5",
            user=user,
        )
        for product in products:
            order.products.add(product)
        self.stdout.write(f"Created order {order}")
