from django.conf import settings
from django.db import models


class Booking(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="пользователь",
    )
    workshop = models.ForeignKey(
        "workshops.Workshop",
        on_delete=models.CASCADE,
        related_name="bookings",
        verbose_name="мастер-класс",
    )
    created_at = models.DateTimeField("создано", auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)
        verbose_name = "бронирование"
        verbose_name_plural = "бронирования"
        constraints = [
            models.UniqueConstraint(
                fields=("user", "workshop"),
                name="unique_user_workshop_booking",
            ),
        ]

    def __str__(self):
        return f"{self.user} — {self.workshop}"
