from django.db import models
from django.urls import reverse


class ArticleQuerySet(models.QuerySet):
    def published(self):
        return self.filter(published_at__isnull=False).order_by("-published_at")


class Article(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField(null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)

    objects = ArticleQuerySet.as_manager()

    def get_absolute_url(self):
        return reverse("blogapp:article", kwargs={"pk": self.pk})
