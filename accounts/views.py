from django.shortcuts import render
from django.contrib.auth import login, logout
from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.authtoken.models import Token

from .serializers import (
    LoginCuentaSerializer,
    PerfilCuentaSerializer,
    RegistroCuentaSerializer,
)


class RegistroAPIView(APIView):
    """POST /api/cuentas/registro/ -> Crea una cuenta de usuario."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = RegistroCuentaSerializer(data=request.data)
        if serializer.is_valid():
            usuario = serializer.save()
            return Response(
                {
                    "mensaje": "Usuario registrado correctamente.",
                    "usuario": PerfilCuentaSerializer(usuario).data,
                },
                status=status.HTTP_201_CREATED,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginAPIView(APIView):
    """POST /api/accounts/login/ -> Inicia sesión y valida credenciales."""

    permission_classes = [permissions.AllowAny]

    def post(self, request):
        serializer = LoginCuentaSerializer(data=request.data)
        if serializer.is_valid():
            usuario = serializer.validated_data["user"]
            login(request, usuario)
            token, _ = Token.objects.get_or_create(user=usuario)
            return Response(
                {
                    "mensaje": "Sesión iniciada correctamente.",
                    "token": token.key,
                    "usuario": PerfilCuentaSerializer(usuario).data,
                },
                status=status.HTTP_200_OK,
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PerfilAPIView(APIView):
    """GET /api/cuentas/perfil/ -> Retorna los datos del usuario en sesión."""

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        serializer = PerfilCuentaSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutAPIView(APIView):
    """POST /api/cuentas/logout/ -> Cierra la sesión actual."""

    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        logout(request)
        return Response(
            {"mensaje": "Sesión cerrada correctamente."},
            status=status.HTTP_200_OK,
        )