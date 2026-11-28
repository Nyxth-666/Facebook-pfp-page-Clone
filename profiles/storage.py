import mimetypes

from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.urls import reverse


class DatabaseStorage(Storage):
    """Stores uploaded files in the database (for hosts with a read-only disk)."""

    def _model(self):
        from .models import StoredFile  # imported here to avoid circular imports
        return StoredFile

    def _open(self, name, mode="rb"):
        obj = self._model().objects.get(name=name)
        return ContentFile(bytes(obj.data), name=name)

    def _save(self, name, content):
        self._model().objects.create(
            name=name,
            data=b"".join(content.chunks()),
            content_type=mimetypes.guess_type(name)[0] or "application/octet-stream",
        )
        return name

    def exists(self, name):
        return self._model().objects.filter(name=name).exists()

    def delete(self, name):
        self._model().objects.filter(name=name).delete()

    def size(self, name):
        return len(self._model().objects.get(name=name).data)

    def url(self, name):
        return reverse("profiles:media", args=[name])