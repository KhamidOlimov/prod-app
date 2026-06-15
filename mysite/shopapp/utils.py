from django.http import HttpResponse


def add_two_numbers(a, b):
    return a + b


def make_csv_response(filename: str) -> HttpResponse:
    """Return an HttpResponse pre-configured for CSV file download."""
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f"attachment; filename={filename}"
    return response
