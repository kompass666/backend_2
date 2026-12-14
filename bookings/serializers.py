from django.utils import timezone
from rest_framework import serializers

from bookings.models import Booking
from bookings.services import DUPLICATE_MESSAGE, create_booking
from workshops.models import Workshop
from workshops.serializers import WorkshopShortSerializer


class BookingSerializer(serializers.ModelSerializer):
    workshop = WorkshopShortSerializer(read_only=True)
    workshop_id = serializers.PrimaryKeyRelatedField(
        queryset=Workshop.objects.all(),
        source="workshop",
        write_only=True,
    )

    class Meta:
        model = Booking
        fields = ("id", "workshop", "workshop_id", "created_at")
        read_only_fields = ("id", "created_at")

    def validate_workshop_id(self, workshop):
        user = self.context["request"].user
        if workshop.starts_at <= timezone.now():
            raise serializers.ValidationError("Мастер-класс уже прошёл.")
        if Booking.objects.filter(user=user, workshop=workshop).exists():
            raise serializers.ValidationError(DUPLICATE_MESSAGE)
        return workshop

    def create(self, validated_data):
        return create_booking(
            user=self.context["request"].user,
            workshop=validated_data["workshop"],
        )
