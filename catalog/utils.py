from pathlib import Path
from uuid import uuid4


def generate_photo_name(instance, filename):
    extension = Path(filename).suffix.lower()
    folder = instance._meta.model_name
    return f"{folder}/{uuid4().hex}{extension}"
