from rest_framework import serializers

from workshops.models import Workshop


class WorkshopSerializer(serializers.ModelSerializer):
    seats_left = serializers.SerializerMethodField()

    class Meta:
        model = Workshop
        fields = (
            "id",
            "title",
            "description",
            "location",
            "starts_at",
            "capacity",
            "seats_left",
        )

    def get_seats_left(self, obj):
        booked = getattr(obj, "bookings_count", 0)
        return max(obj.capacity - booked, 0)

    def validate_capacity(self, value):
        booked = getattr(self.instance, "bookings_count", 0)
        if value < booked:
            raise serializers.ValidationError(
                "Вместимость не может быть меньше числа бронирований."
            )
        return value


class WorkshopShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workshop
        fields = ("id", "title", "location", "starts_at")
