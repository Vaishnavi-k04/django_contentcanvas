from django.contrib import admin
from app1.models import category,article

# Register your models here.
class cat_admin(admin.ModelAdmin):
    list_display=['category_name']

admin.site.register(category,cat_admin)

class art_admin(admin.ModelAdmin):
    list_display=['title']
    prepopulated_fields={
        'slug':('title',)
    }
admin.site.register(article,art_admin)