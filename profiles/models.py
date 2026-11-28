from django.db import models


class StoredFile(models.Model):
    """Used only when DB_MEDIA=True (Vercel). Holds uploaded images."""
    name = models.CharField(max_length=255, unique=True)
    data = models.BinaryField()
    content_type = models.CharField(max_length=100)


class Profile(models.Model):
    RELATIONSHIP_CHOICES = [
        ("", "Prefer not to say"),
        ("single", "Single"),
        ("in_relationship", "In a relationship"),
        ("married", "Married"),
        ("complicated", "It's complicated"),
    ]

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    bio = models.CharField(max_length=101, blank=True)
    works_at = models.CharField(max_length=100, blank=True)
    studied_at = models.CharField(max_length=100, blank=True)
    lives_in = models.CharField(max_length=100, blank=True)
    from_city = models.CharField(max_length=100, blank=True)
    relationship = models.CharField(max_length=20, choices=RELATIONSHIP_CHOICES, blank=True)
    picture = models.ImageField(upload_to="profile_pics/", blank=True)
    cover = models.ImageField(upload_to="covers/", blank=True)

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"


class Post(models.Model):
    content = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.content[:40]