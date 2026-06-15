from csv import DictReader
from io import TextIOWrapper

from shopapp.models import Product

ALLOWED_CSV_FIELDS = {"name", "description", "price", "discount"}


def save_csv_products(file, encoding):
    csv_file = TextIOWrapper(
        file,
        encoding=encoding,
    )
    reader = DictReader(csv_file)

    products = [
        Product(**{k: v for k, v in row.items() if k in ALLOWED_CSV_FIELDS})
        for row in reader
    ]
    Product.objects.bulk_create(products)
    return products
