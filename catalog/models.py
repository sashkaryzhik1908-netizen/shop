from django.db import models
from django.urls import reverse

from .utils import generate_photo_name


class Category(models.Model):
    name = models.CharField(
        max_length=255,
        verbose_name="Категория товаров",
        help_text="Введите название категории",
    )
    description = models.TextField(
        blank=True,
        default="Описание категории отсутствует",
        verbose_name="Описание категории",
        help_text="Введите описание категории",
    )
    photo = models.ImageField(
        upload_to=generate_photo_name,
        blank=True,
        default="default_photo.jpg",
        verbose_name="Фото категории",
        help_text="Загрузите фото категории",
    )

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("catalog:category_detail", kwargs={"category_id": self.pk})

    class Meta:
        verbose_name = "категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]


class Product(models.Model):
    name = models.CharField(
        max_length=255,
        verbose_name="Название товара",
        help_text="Введите название товара",
    )
    description = models.TextField(
        verbose_name="Описание товара", help_text="Введите описание товара"
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Цена",
        help_text="Введите цену товара",
    )
    photo = models.ImageField(
        upload_to=generate_photo_name,
        blank=True,
        default="default_photo.jpg",
        verbose_name="Фото",
        help_text="Загрузите фото товара",
    )
    created_time = models.CharField(
        max_length=255,
        blank=True,
        default="",
        verbose_name="Время на изготовление",
        help_text="Введите время на изготовление товара",
    )
    is_available = models.BooleanField(
        default=False,
        verbose_name="В наличии",
        help_text="Отметьте, если товар в наличии",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категория",
        help_text="Выберите категорию товара",
    )

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("catalog:product_detail", kwargs={"product_id": self.pk})

    class Meta:
        verbose_name = "товар"
        verbose_name_plural = "Товары"
        ordering = ["-is_available", "-price", "name"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(price__gte=0),
                name="product_price_non_negative",
            )
        ]
