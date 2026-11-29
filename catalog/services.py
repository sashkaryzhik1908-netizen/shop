from django.shortcuts import get_object_or_404

from .models import Category, Product


def get_index_images(image_dir):
    return [
        f"images/index/{file.name}"
        for file in sorted(image_dir.iterdir())
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    ]


def get_category(category_id):
    return get_object_or_404(Category, pk=category_id)


def get_product(product_id):
    return get_object_or_404(Product, pk=product_id)
