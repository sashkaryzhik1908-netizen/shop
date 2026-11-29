from django.contrib import admin
from django.contrib.auth.models import Group

from .models import Category, Product


admin.site.empty_value_display = "-пусто-"


class ProductInline(admin.TabularInline):
    model = Product
    extra = 1


class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")
    search_fields = ("name",)
    inlines = (ProductInline,)


class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "is_available", "category")
    list_filter = ("is_available", "category")
    list_editable = ("price", "is_available")
    list_display_links = ("name",)
    search_fields = ("name", "category__name")


admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.unregister(Group)
