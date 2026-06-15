import csv

from django.db.models import QuerySet
from django.db.models.options import Options
from django.http import HttpRequest

from .utils import make_csv_response


class ExportAsCSVMixin:
    def export_as_csv(self, request: HttpRequest, queryset: QuerySet):
        meta: Options = self.model._meta
        field_names = [field.name for field in meta.fields]

        response = make_csv_response(f"{meta}-export.csv")
        writer = csv.writer(response)

        writer.writerow(field_names)
        for obj in queryset:
            writer.writerow([getattr(obj, field) for field in field_names])

        return response

    export_as_csv.short_description = "Export as CSV"
