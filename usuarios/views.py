from rest_framework import permissions, viewsets
from accounts.models import Usuario
from .serializers import UsuarioSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    """
    Endpoints CRUD en /api/usuarios/:
    - GET /api/usuarios/
    - POST /api/usuarios/
    - GET / PUT / PATCH / DELETE /api/usuarios/{id}/
    """

    queryset = Usuario.objects.all().order_by("id")
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]
