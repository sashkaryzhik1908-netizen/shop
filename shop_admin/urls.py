from django.urls import path
from .views import (
    admin_panel,
    admin_list_categories,
    admin_list_products,
    add_category,
    edit_category,
    delete_category,
    add_product,
    edit_product,
    delete_product,
)

app_name = "shop_admin"

urlpatterns = [
    path("admin_panel/", admin_panel, name="admin_panel"),
    path("admin_list_categories/", admin_list_categories, name="admin_list_categories"),
    path("admin_list_products/", admin_list_products, name="admin_list_products"),
    path("add_category/", add_category, name="add_category"),
    path("edit_category/<int:category_id>/", edit_category, name="edit_category"),
    path("delete_category/<int:category_id>/", delete_category, name="delete_category"),
    path("add_product/", add_product, name="add_product"),
    path("edit_product/<int:product_id>/", edit_product, name="edit_product"),
    path("delete_product/<int:product_id>/", delete_product, name="delete_product"),
]
