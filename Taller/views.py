from django.shortcuts import render

# Create your views here.
from django.db.models import ProtectedError
from rest_framework import permissions, status, viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo
from .serializers import (
    CategoriaServicioSerializer,
    ClienteSerializer,
    OrdenTrabajoSerializer,
    VehiculoSerializer,
)


class EsAdminOSoloLectura(permissions.BasePermission):
    """Permite lectura a cualquier usuario autenticado; escritura a staff/superuser."""

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if request.method in permissions.SAFE_METHODS:
            return True
        return bool(request.user.is_staff or request.user.is_superuser)


class EliminacionProtegida:
    """Si el registro tiene órdenes asociadas (PROTECT), responde 400 en vez de 500."""

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "No se puede eliminar: tiene órdenes de trabajo asociadas."},
                status=status.HTTP_400_BAD_REQUEST,
            )


class ClienteViewSet(EliminacionProtegida, viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]


class CategoriaServicioViewSet(EliminacionProtegida, viewsets.ModelViewSet):
    serializer_class = CategoriaServicioSerializer
    permission_classes = [EsAdminOSoloLectura]

    def get_queryset(self):
        queryset = CategoriaServicio.objects.all()
        activa_param = self.request.query_params.get("activa")
        if activa_param is not None:
            valor = activa_param.strip().lower()
            if valor in ("true", "1"):
                queryset = queryset.filter(activa=True)
            elif valor in ("false", "0"):
                queryset = queryset.filter(activa=False)
        return queryset


class VehiculoViewSet(EliminacionProtegida, viewsets.ModelViewSet):
    queryset = Vehiculo.objects.select_related("propietario").all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsAuthenticated]


class OrdenTrabajoViewSet(EliminacionProtegida, viewsets.ModelViewSet):
    queryset = OrdenTrabajo.objects.select_related("vehiculo", "categoria").all()
    serializer_class = OrdenTrabajoSerializer
    permission_classes = [IsAuthenticated]
