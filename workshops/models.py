from django.core.validators import MinValueValidator
from django.db import models


class Workshop(models.Model):
    title = models.CharField("название", max_length=200)
    description = models.TextField("описание", blank=True)
    location = models.CharField("место", max_length=200, blank=True)
    starts_at = models.DateTimeField("начало")
    capacity = models.PositiveIntegerField(
        "вместимость",
        validators=[MinValueValidator(1)],
    )
    created_at = models.DateTimeField("создан", auto_now_add=True)

    class Meta:
        ordering = ("starts_at",)
        verbose_name = "мастер-класс"
        verbose_name_plural = "мастер-классы"

    def __str__(self):
        return self.title
