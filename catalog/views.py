from django.shortcuts import get_object_or_404, render

from catalog.models import Category, Product
from .services import get_index_images, get_category, get_product

from .constaints import IMAGE_DIR


def index(request):
    images = get_index_images(IMAGE_DIR)
    context = {"title": "Главная страница", "images": images}
    return render(request, "catalog/index.html", context)


def about(request):
    context = {
        "title": "О нас",
    }
    return render(request, "catalog/about.html", context)


def category_detail(request, category_id):
    category = get_category(category_id)
    context = {
        "title": f"Категория: {category.name}",
        "category": category,
    }
    return render(
        request,
        "catalog/category_detail.html",
        context,
    )


def product_detail(request, product_id):
    product = get_product(product_id)
    context = {
        "title": f"Продукт: {product.name}",
        "product": product,
    }
    return render(request, "catalog/product_detail.html", context)
