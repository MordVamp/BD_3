from django.contrib import admin
from .models import Product

# Register your models here.

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	list_display = ('name', 'ppu', 'in_stock', 'sold', 'last_sup')
	search_fields = ('name',)
	list_filter = ('last_sup',)