from rest_framework import permissions, viewsets
from .models import DetalleMaterial, Material, ProductoCrochet
from .serializers import (
    DetalleMaterialSerializer,
    MaterialSerializer,
    ProductoCrochetSerializer,
)


class MaterialViewSet(viewsets.ModelViewSet):
    """CRUD para /api/productos/materiales/."""

    queryset = Material.objects.all().order_by("id")
    serializer_class = MaterialSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class ProductoCrochetViewSet(viewsets.ModelViewSet):
    """CRUD para /api/productos/piezas/ (costeo y trazabilidad de piezas)."""

    queryset = (
        ProductoCrochet.objects.select_related("tejedor")
        .prefetch_related("detalles_material__material")
        .order_by("-fecha_creacion")
    )
    serializer_class = ProductoCrochetSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class DetalleMaterialViewSet(viewsets.ModelViewSet):
    """CRUD para /api/productos/detalles/ (insumos asociados a cada pieza)."""

    queryset = (
        DetalleMaterial.objects.select_related("producto", "material")
        .order_by("id")
    )
    serializer_class = DetalleMaterialSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]