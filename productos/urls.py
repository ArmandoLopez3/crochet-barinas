from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import (
    DetalleMaterialViewSet,
    MaterialViewSet,
    ProductoCrochetViewSet,
)

router = DefaultRouter()
router.register(r"materiales", MaterialViewSet, basename="materiales")
router.register(r"piezas", ProductoCrochetViewSet, basename="piezas-crochet")
router.register(r"detalles", DetalleMaterialViewSet, basename="detalles-material")

urlpatterns = [
    path("", include(router.urls)),
]