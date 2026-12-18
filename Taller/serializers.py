from decimal import Decimal
import re
from rest_framework import serializers
from .models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo


RUT_REGEX = re.compile(r"^[0-9]{7,8}-[0-9Kk]$")
ALFANUM_REGEX = re.compile(r"^[A-Za-z0-9]+$")


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ["id", "rut", "nombre", "correo", "telefono"]

    def validate_rut(self, value):
        if value is None or any(ch.isspace() for ch in value):
            raise serializers.ValidationError(
                "El RUT no debe contener espacios y debe incluir guion verificador (ej. 12345678-5)."
            )
        normalizado = value.upper().strip()
        if "-" not in normalizado or not RUT_REGEX.match(normalizado):
            raise serializers.ValidationError(
                "Formato de RUT inválido. Use el formato 12345678-K sin espacios."
            )
        return normalizado


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = ["id", "nombre", "descripcion", "activa"]


class VehiculoSerializer(serializers.ModelSerializer):
    propietario_nombre = serializers.CharField(source="propietario.nombre", read_only=True)
    propietario_rut = serializers.CharField(source="propietario.rut", read_only=True)

    class Meta:
        model = Vehiculo
        fields = [
            "id",
            "patente",
            "marca",
            "modelo",
            "anio",
            "propietario",
            "propietario_nombre",
            "propietario_rut",
        ]

    def validate_patente(self, value):
        if not value:
            raise serializers.ValidationError("La patente es obligatoria.")
        normalizada = "".join(value.split()).upper()
        if not ALFANUM_REGEX.match(normalizada) or len(normalizada) < 6:
            raise serializers.ValidationError(
                "La patente debe contener al menos 6 caracteres alfanuméricos."
            )
        return normalizada

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError(
                "El año del vehículo debe estar comprendido entre 1960 y 2027."
            )
        return value


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source="vehiculo.patente", read_only=True)
    categoria_nombre = serializers.CharField(source="categoria.nombre", read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = [
            "id",
            "folio",
            "vehiculo",
            "vehiculo_patente",
            "categoria",
            "categoria_nombre",
            "diagnostico",
            "costo_total",
            "estado",
            "fecha_creacion",
        ]
        read_only_fields = ["fecha_creacion"]

    def validate_costo_total(self, value):
        if value is None or value <= Decimal("0"):
            raise serializers.ValidationError(
                "El costo_total debe ser estrictamente mayor a 0."
            )
        return value

    def validate(self, attrs):
        categoria = attrs.get("categoria")
        if categoria is None and self.instance is not None:
            categoria = self.instance.categoria

        if categoria is not None and not categoria.activa:
            raise serializers.ValidationError({
                "categoria": "No se puede crear ni actualizar una orden asociada a una categoría de servicio inactiva (activa=False)."
            })

        estado = attrs.get("estado")
        if estado is None and self.instance is not None:
            estado = self.instance.estado

        diagnostico = attrs.get("diagnostico")
        if diagnostico is None and self.instance is not None:
            diagnostico = self.instance.diagnostico

        if estado == OrdenTrabajo.ESTADO_FINALIZADA:
            texto_diagnostico = (diagnostico or "").strip()
            if len(texto_diagnostico) < 15:
                raise serializers.ValidationError({
                    "diagnostico": "Para marcar una orden como FINALIZADA, el diagnóstico debe tener al menos 15 caracteres."
                })

        return attrs
