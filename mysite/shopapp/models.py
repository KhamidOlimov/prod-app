from typing import TYPE_CHECKING

from django.contrib.auth.models import User
from django.db import models
from django.db.models import Manager


def _product_upload_path(pk, subdir: str, filename: str) -> str:
    return f"products/product_{pk}/{subdir}/{filename}"


def product_preview_directory_path(instance: "Product", filename: str) -> str:
    return _product_upload_path(instance.pk, "preview", filename)


def product_images_directory_path(instance: "ProductImage", filename: str) -> str:
    return _product_upload_path(instance.product.pk, "images", filename)


class Product(models.Model):
    class Meta:
        ordering = ["name", "price"]

    name = models.CharField(max_length=100, db_index=True)
    description = models.TextField(null=False, blank=True, db_index=True)
    price = models.DecimalField(default=0, max_digits=8, decimal_places=2)
    discount = models.SmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    archived = models.BooleanField(default=False)
    preview = models.ImageField(null=True, blank=True, upload_to=product_preview_directory_path)

    def __str__(self):
        return f"Product(pk={self.pk}, name={self.name!r})"

    if TYPE_CHECKING:
        objects: Manager


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to=product_images_directory_path)
    description = models.CharField(max_length=200, null=False, blank=True)


class OrderQuerySet(models.QuerySet):
    def with_details(self):
        return self.select_related("user").prefetch_related("products")


class Order(models.Model):
    delivery_address = models.TextField(null=True, blank=True)
    promocode = models.CharField(max_length=20, null=False, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    products = models.ManyToManyField(Product, related_name="orders")
    receipt = models.FileField(null=True, upload_to='orders/receipts/')

    objects = OrderQuerySet.as_manager()
