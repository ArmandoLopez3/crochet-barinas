from rest_framework import serializers
from accounts.models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    """Serializador CRUD para el modelo Usuario."""

    password = serializers.CharField(write_only=True, required=False, min_length=6)
    rol_display = serializers.CharField(source="get_rol_display", read_only=True)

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
            "rol_display",
            "telefono",
            "ubicacion",
            "is_active",
        ]
        read_only_fields = ["id", "rol_display"]

    def create(self, validated_data):
        # Si envían contraseña al crear desde API, se hashea correctamente
        password = validated_data.pop("password", None)
        usuario = Usuario(**validated_data)
        if password:
            usuario.set_password(password)
        else:
            usuario.set_unusable_password()
        usuario.save()
        return usuario

    def update(self, instance, validated_data):
        # Solo re-hashea la contraseña si se incluye en la actualización
        password = validated_data.pop("password", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance