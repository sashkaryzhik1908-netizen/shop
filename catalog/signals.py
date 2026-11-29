from django.db import transaction
from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver

from catalog.models import Category, Product


@receiver(post_delete, sender=Product)
@receiver(post_delete, sender=Category)
def delete_photo(sender, instance, using, **kwargs):
    default_photo = instance._meta.get_field("photo").get_default()

    if instance.photo and instance.photo.name != default_photo:
        storage = instance.photo.storage
        name = instance.photo.name

        transaction.on_commit(
            lambda: storage.delete(name),
            using=using,
        )

@receiver(pre_save, sender=Product)
@receiver(pre_save, sender=Category)
def delete_old_photo(sender, instance, using, **kwargs):
    if not instance.pk:
        return

    old_instance = sender.objects.using(using).filter(
        pk=instance.pk
    ).first()

    if old_instance is None:
        return

    old_photo = old_instance.photo
    new_photo = instance.photo

    default_photo = instance._meta.get_field("photo").get_default()

    if (
        old_photo
        and old_photo.name != default_photo
        and old_photo.name != new_photo.name
    ):
        storage = old_photo.storage
        name = old_photo.name

        transaction.on_commit(
            lambda: storage.delete(name),
            using=using,
        )