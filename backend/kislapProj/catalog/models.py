from django.db import models


class Font(models.Model):
    font_id = models.BigAutoField(primary_key=True)
    slug = models.CharField(max_length=60, unique=True)
    family = models.CharField(max_length=120)
    description = models.CharField(max_length=300)
    category = models.CharField(max_length=30)
    glyph_count = models.PositiveIntegerField()
    character_count = models.PositiveIntegerField()
    otf_file = models.CharField(max_length=200)
    ttf_file = models.CharField(max_length=200)
    woff2_file = models.CharField(max_length=200)
    zip_file = models.CharField(max_length=200)
    position = models.PositiveIntegerField()
    updated_at = models.DateTimeField()

    def __str__(self):
        return self.family


class Bundle(models.Model):
    bundle_id = models.PositiveSmallIntegerField(primary_key=True)
    price_label = models.CharField(max_length=40)
    checkout_url = models.CharField(max_length=500, default="", db_default="")
    updated_at = models.DateTimeField()

    def __str__(self):
        return self.price_label
