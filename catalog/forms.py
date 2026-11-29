from django.forms import ModelForm
from catalog.models import Category, Product
from django import forms


class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ("name", "description", "photo")
        labels = {
            "name": "Название категории",
            "description": "Описание категории",
            "photo": "Фото категории",
        }
        error_messages = {
            "name": {
                "required": "Пожалуйста, введите название категории",
            },
            "description": {
                "required": "Пожалуйста, введите описание категории",
            },
            "photo": {
                "required": "Пожалуйста, загрузите фото категории",
            },
        }
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "photo": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = (
            "name",
            "description",
            "price",
            "photo",
            "created_time",
            "is_available",
            "category",
        )
        labels = {
            "name": "Название товара",
            "description": "Описание товара",
            "price": "Цена",
            "photo": "Фото",
            "created_time": "Время на изготовление",
            "is_available": "Доступность",
            "category": "Категория",
        }
        error_messages = {
            "name": {
                "required": "Пожалуйста, введите название товара",
            },
            "description": {
                "required": "Пожалуйста, введите описание товара",
            },
            "price": {
                "required": "Пожалуйста, введите цену товара",
                "invalid": "Пожалуйста, введите корректную цену",
            },
            "photo": {
                "required": "Пожалуйста, загрузите фото товара",
            },
        }
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(attrs={"class": "form-control"}),
            "price": forms.NumberInput(attrs={"class": "form-control"}),
            "photo": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "created_time": forms.TextInput(attrs={"class": "form-control"}),
            "is_available": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "category": forms.Select(attrs={"class": "form-select"}),
        }
