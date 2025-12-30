from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class category(models.Model):
    category_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name

status_choice=[
    ('drafts','Drafts'),
    ('published','Published')
]


class article(models.Model):
        title = models.CharField(max_length=100)
        slug = models.SlugField(max_length=100)
        summary = models.TextField(max_length=1000)
        description = models.TextField(max_length=5000)
        author = models.ForeignKey(to=User, on_delete=models.CASCADE)
        category = models.ForeignKey(to=category, on_delete=models.CASCADE)
        updated_at = models.DateTimeField(auto_now=True)
        image = models.ImageField(upload_to='finalone/media')
        status = models.CharField(choices = status_choice, max_length=100)
        is_trending = models.BooleanField(default=False)


