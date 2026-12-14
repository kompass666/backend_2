from django.db import IntegrityError, transaction
from rest_framework.exceptions import ValidationError

from bookings.models import Booking
from workshops.models import Workshop

NO_SEATS_MESSAGE = "Свободных мест нет."
DUPLICATE_MESSAGE = "Вы уже записаны на этот мастер-класс."


@transaction.atomic
def create_booking(user, workshop):
    locked = Workshop.objects.select_for_update().get(pk=workshop.pk)
    if locked.bookings.count() >= locked.capacity:
        raise ValidationError({"workshop_id": [NO_SEATS_MESSAGE]})
    try:
        with transaction.atomic():
            return Booking.objects.create(user=user, workshop=locked)
    except IntegrityError:
        raise ValidationError({"workshop_id": [DUPLICATE_MESSAGE]})
