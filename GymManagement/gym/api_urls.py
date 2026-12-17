from rest_framework.routers import DefaultRouter
from .api_views import PersonViewSet

router = DefaultRouter()

router.register('persons', PersonViewSet)

urlpatterns = router.urls