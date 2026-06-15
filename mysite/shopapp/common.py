import logging
from csv import DictReader
from io import TextIOWrapper

from django.db import IntegrityError

from shopapp.models import Product

logger = logging.getLogger(__name__)


def save_csv_products(file, encoding):
    csv_file = TextIOWrapper(
        file,
        encoding=encoding or "utf-8",
    )
    reader = DictReader(csv_file)

    if reader.fieldnames is None:
        raise ValueError("CSV file is empty or has no header row")

    expected_fields = {"name", "description", "price", "discount"}
    actual_fields = set(reader.fieldnames)
    missing = expected_fields - actual_fields
    if missing:
        raise ValueError(
            f"CSV is missing required columns: {', '.join(sorted(missing))}"
        )

    products = []
    for row_num, row in enumerate(reader, start=2):
        try:
            products.append(Product(**row))
        except (TypeError, ValueError) as exc:
            raise ValueError(
                f"Invalid data on row {row_num}: {exc}"
            ) from exc

    try:
        Product.objects.bulk_create(products)
    except IntegrityError as exc:
        raise ValueError(
            f"Database error while importing products: {exc}"
        ) from exc

    return products
