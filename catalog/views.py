from pathlib import Path
from conf import settings
from django.shortcuts import render

from catalog.models import Category, Product


def index(request):
    image_dir = settings.BASE_DIR / "static" / "images" / "index"

    images = [
        f"images/index/{file.name}"
        for file in sorted(image_dir.iterdir())
        if file.is_file() and file.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    ]

    return render(request, "catalog/index.html", {"images": images})


def about(request):
    return render(request, "catalog/about.html")


def category_detail(request, category_id):
    category = Category.objects.get(id=category_id)
    return render(
        request,
        "catalog/category_detail.html",
        {"category": category},
    )


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, "catalog/product_detail.html", {"product": product})