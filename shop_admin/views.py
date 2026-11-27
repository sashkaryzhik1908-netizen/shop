from django.shortcuts import get_object_or_404, render, redirect
from catalog.models import Category, Product
from catalog.forms import CategoryForm, ProductForm

def admin_panel(request):
    categories = Category.objects.all()
    products = Product.objects.all()
    return render(request, "shop_admin/admin_panel.html", {"categories": categories, "products": products})

def admin_list_categories(request):
    return render(request, "shop_admin/admin_list_categories.html")

def admin_list_products(request):
    return render(request, "shop_admin/admin_list_products.html")

def add_category(request):
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            category= form.save()
            return redirect(category.get_absolute_url())
    else:
        form = CategoryForm()

    return render(request, "shop_admin/add_category.html", {"form": form})


def edit_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            category = form.save()
            return redirect(category.get_absolute_url())
    else:
        form = CategoryForm(instance=category)

    return render(request, "shop_admin/edit_category.html", {"form": form, "category": category})


def delete_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    if request.method == "POST":
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            category = form.save(commit=False)
            return render(request, "shop_admin/category_deleted.html")
    else:
        form = CategoryForm(instance=category)

    return render(request, "shop_admin/delete_category.html", {"form": form, "category": category})


def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save()
            return redirect(product.get_absolute_url())
    else:
        form = ProductForm()

    return render(request, "shop_admin/add_product.html", {"form": form})

def edit_product(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save()
            return redirect(product.get_absolute_url())
    else:
        form = ProductForm(instance=product)

    return render(request, "shop_admin/edit_product.html", {"form": form, "product": product})


def delete_product(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            product = form.save(commit=False)
            return render(request, "shop_admin/product_deleted.html")
    else:
        form = ProductForm(instance=product)

    return render(request, "shop_admin/delete_product.html", {"form": form, "product": product})

