from django.db import models

# Create your models here.
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField()
    url = models.URLField(null=True, blank=True)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title