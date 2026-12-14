from rest_framework.routers import SimpleRouter

from workshops.views import WorkshopViewSet

router = SimpleRouter()
router.register("workshops", WorkshopViewSet, basename="workshop")

urlpatterns = router.urls
