from django.contrib import admin
from .models import Category, Product
# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock', 'description')
    list_filter = ('category',)
    search_fields = ('name', 'description')
    
admin.site.register(Category)
admin.site.register(Product, ProductAdmin)