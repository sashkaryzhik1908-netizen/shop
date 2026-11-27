from django.urls import path

from .views import index, category_detail, product_detail

app_name = "catalog"

urlpatterns = [
    path("", index, name="index"),
    path("category/<int:category_id>/", category_detail, name="category_detail"),
    path("product/<int:product_id>/", product_detail, name="product_detail"),

]