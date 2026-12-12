from decimal import Decimal
from rest_framework import serializers
from .models import DetalleMaterial, Material, ProductoCrochet


class MaterialSerializer(serializers.ModelSerializer):
    """Valida y serializa insumos (hilos, lana, relleno, etc.)."""

    class Meta:
        model = Material
        fields = ["id", "nombre", "costo_unidad", "unidad_medida"]

    def validate_costo_unidad(self, value):
        if value <= Decimal("0.00"):
            raise serializers.ValidationError("El costo por unidad debe ser mayor a cero.")
        return value


class DetalleMaterialSerializer(serializers.ModelSerializer):
    """Serializa el insumo usado en un producto y calcula su subtotal."""

    material_nombre = serializers.CharField(source="material.nombre", read_only=True)
    costo_subtotal = serializers.SerializerMethodField()

    class Meta:
        model = DetalleMaterial
        fields = [
            "id",
            "producto",
            "material",
            "material_nombre",
            "cantidad_usada",
            "costo_subtotal",
        ]

    def validate_cantidad_usada(self, value):
        if value <= Decimal("0.00"):
            raise serializers.ValidationError("La cantidad usada debe ser mayor a cero.")
        return value

    def get_costo_subtotal(self, obj):
        # Usa el método ya definido en el modelo DetalleMaterial
        return round(obj.costo_subtotal(), 2)


class ProductoCrochetSerializer(serializers.ModelSerializer):
    """Serializa piezas de crochet, valida tejedor/valores y expone costo total."""

    tejedor_username = serializers.CharField(source="tejedor.username", read_only=True)
    detalles_material = DetalleMaterialSerializer(many=True, read_only=True)
    costo_total_produccion = serializers.SerializerMethodField()

    class Meta:
        model = ProductoCrochet
        fields = [
            "id",
            "tejedor",
            "tejedor_username",
            "nombre",
            "descripcion",
            "horas_trabajo",
            "precio_hora",
            "precio_venta",
            "costo_total_produccion",
            "detalles_material",
            "fecha_creacion",
        ]
        read_only_fields = ["id", "fecha_creacion"]

    def validate_tejedor(self, value):
        # Refuerza la restricción limit_choices_to={'rol': 'TEJEDOR'} a nivel de API
        if value.rol != "TEJEDOR":
            raise serializers.ValidationError(
                "Solo un usuario con rol 'TEJEDOR' puede asignarse como tejedor del producto."
            )
        return value

    def validate_horas_trabajo(self, value):
        if value <= Decimal("0.00"):
            raise serializers.ValidationError("Las horas de trabajo deben ser mayores a cero.")
        return value

    def validate_precio_hora(self, value):
        if value < Decimal("0.00"):
            raise serializers.ValidationError("El precio por hora no puede ser negativo.")
        return value

    def validate_precio_venta(self, value):
        if value is not None and value < Decimal("0.00"):
            raise serializers.ValidationError("El precio de venta no puede ser negativo.")
        return value

    def get_costo_total_produccion(self, obj):
        # Aprovecha calcular_costo_total() del modelo ProductoCrochet
        return round(obj.calcular_costo_total(), 2)