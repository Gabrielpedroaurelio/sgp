from django.contrib import admin
from .models import Brand , Category, Product
import csv
from django.http import HttpResponse
# Register your models here.
@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display=('name','is_active','description','create_at','updated_at')
    search_fields=('name',)
    list_filter=('is_active',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=('name','is_active','description','create_at','updated_at')
    search_fields=('name',)
    list_filter=('is_active',)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=('title','is_active','brand','category','price','description','create_at','updated_at')
    search_fields=('title','price')
    list_filter=('is_active', 'brand','category')

    def export_to_csv(self, request, queryset):
        response=HttpResponse(content_type='text/csv')
        response['Content-Disposition']='attachment; filename="product.csv"'
        writer=csv.writer(response)
        writer.writerow(['título','marca','categoria','activo','preço','descrição','criado em','Actualizado em' ])
        for product in queryset:
            writer.writerow([product.title, product.brand.name,product.category.name,product.is_active,product.price,product.description,product.create_at,product.updated_at])
        return response
    export_to_csv.short_description='Exportar para CSV'
    actions=[export_to_csv]
