from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('sku', 'description', 'vehicle', 'public_price', 'is_available', 'is_published')
    search_fields = ('sku', 'description', 'vehicle')
    list_filter = ('is_available', 'is_published', 'category')
