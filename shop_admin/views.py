from django.shortcuts import render, redirect
from django.contrib import messages
from django.db import transaction
from catalog.forms import CategoryForm, ProductForm
from catalog.services import get_category, get_product


def admin_panel(request):
    context = {
        "title": "Панель администратора",
    }
    return render(request, "shop_admin/admin_panel.html", context)


def admin_list_categories(request):
    context = {
        "title": "Редактор категорий",
    }
    return render(request, "shop_admin/admin_list_categories.html", context)


def admin_list_products(request):
    context = {
        "title": "Редактор товаров",
    }
    return render(request, "shop_admin/admin_list_products.html", context)


def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            category = form.save()
            messages.success(request, f"Категория {category.name} успешно добавлена.")
            return redirect(category.get_absolute_url())
    else:
        form = CategoryForm()

    context = {"title": "Добавление категории", "form": form}
    return render(request, "shop_admin/add_category.html", context)


def edit_category(request, category_id):
    category = get_category(category_id)
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            with transaction.atomic():
                category = form.save()
                messages.success(request, f"Категория {category.name} успешно обновлена.")
            return redirect(category.get_absolute_url())
    else:
        form = CategoryForm(instance=category)

    context = {"title": "Редактор категории", "form": form, "category": category}
    return render(request, "shop_admin/edit_category.html", context)


def delete_category(request, category_id):
    category = get_category(category_id)
    if request.method == "POST":
        category.delete()
        messages.success(request, f"Категория {category.name} успешно удалена.")
        return redirect("shop_admin:admin_list_categories")

    context = {"title": "Удаление категории", "category": category}
    return render(request, "shop_admin/delete_category.html", context)


def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            messages.success(request, f"Товар {product.name} успешно добавлен.")
            return redirect(product.get_absolute_url())
    else:
        form = ProductForm()
    context = {"title": "Добавление товара", "form": form}
    return render(request, "shop_admin/add_product.html", context)


def edit_product(request, product_id):
    product = get_product(product_id)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            with transaction.atomic():
                product = form.save()
                messages.success(request, f"Товар {product.name} успешно обновлен.")
            return redirect(product.get_absolute_url())
    else:
        form = ProductForm(instance=product)

    context = {"title": "Редактор товара", "form": form, "product": product}
    return render(request, "shop_admin/edit_product.html", context)


def delete_product(request, product_id):
    product = get_product(product_id)
    if request.method == "POST":
        product.delete()
        messages.success(request, f"Товар {product.name} успешно удален.")
        return redirect("shop_admin:admin_list_products")

    context = {"title": "Удаление товара", "product": product}
    return render(request, "shop_admin/delete_product.html", context)
