from django.db.models import Count
from rest_framework import viewsets

from users.permissions import IsAdminOrReadOnly
from workshops.models import Workshop
from workshops.serializers import WorkshopSerializer


class WorkshopViewSet(viewsets.ModelViewSet):
    queryset = Workshop.objects.annotate(bookings_count=Count("bookings"))
    serializer_class = WorkshopSerializer
    permission_classes = (IsAdminOrReadOnly,)
