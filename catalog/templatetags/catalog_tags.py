from django import template
from catalog.models import Category, Product

register = template.Library()


@register.simple_tag
def get_all_categories():
    return Category.objects.all()


@register.simple_tag
def get_all_products():
    return Product.objects.all()
