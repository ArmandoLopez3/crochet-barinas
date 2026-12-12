from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
from .models import Usuario

class RegistroCuentaSerializer(serializers.ModelSerializer):
    """Registra un nuevo usuario validando contraseña y campos."""

    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = Usuario
        fields = [
            "id",
            "username",
            "email",
            "password",
            "first_name",
            "last_name",
            "rol",
            "telefono",
            "ubicacion",
        ]

    def validate_username(self, value):
        Usuario = get_user_model()
        if Usuario.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("Ese nombre de usuario ya está registrado.")
        return value

    def create(self, validated_data):
        Usuario = get_user_model()
        password = validated_data.pop("password")
        usuario = Usuario(**validated_data)
        usuario.set_password(password)
        usuario.save()
        return usuario


class LoginCuentaSerializer(serializers.Serializer):
    """Autentica al usuario mediante username y password."""

    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True, required=True)

    def validate(self, attrs):
        user = authenticate(
            username=attrs.get("username"),
            password=attrs.get("password"),
        )
        if not user:
            raise serializers.ValidationError("Usuario o contraseña incorrectos.")
        if not user.is_active:
            raise serializers.ValidationError("La cuenta está desactivada.")
        attrs["user"] = user
        return attrs


class PerfilCuentaSerializer(serializers.ModelSerializer):
    """Muestra los datos del usuario autenticado junto con la etiqueta legible del rol."""

    rol_display = serializers.CharField(source="get_rol_display", read_only=True)

    class Meta:
        model = Usuario
        fields = [
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "rol",
            "rol_display",
            "telefono",
            "ubicacion",
        ]
        read_only_fields = ["id", "username", "rol_display"]