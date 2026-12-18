"""Uso: python manage.py cargar_datos  (roles, usuarios demo y datos de prueba)."""
import os

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from Taller.models import CategoriaServicio, Cliente, OrdenTrabajo, Vehiculo


class Command(BaseCommand):
    help = 'Carga roles, usuarios de demostración y datos de prueba.'

    def handle(self, *args, **options):
        clave = os.getenv('DEMO_PASSWORD', 'RutaSur2026!')

        # admin puede escribir en todo; tecnico es un usuario normal (solo lectura en categorías)
        for usuario, es_admin in [('admin', True), ('tecnico', False)]:
            user, _ = User.objects.get_or_create(username=usuario)
            user.set_password(clave)
            user.is_staff = user.is_superuser = es_admin
            user.save()

        clientes = [
            Cliente.objects.get_or_create(rut=rut, defaults={
                'nombre': nombre, 'correo': correo, 'telefono': fono})[0]
            for rut, nombre, correo, fono in [
                ('76123456-0', 'Transportes Andes SpA', 'contacto@andes.cl', '+56911111111'),
                ('12345678-5', 'María González', 'maria.gonzalez@example.com', '+56922222222'),
                ('11111111-1', 'Pedro Soto', 'pedro.soto@example.com', '+56933333333'),
            ]
        ]

        categorias = [
            CategoriaServicio.objects.get_or_create(nombre=nombre, defaults={
                'descripcion': desc, 'activa': activa})[0]
            for nombre, desc, activa in [
                ('Mantención Preventiva', 'Cambio de aceite, filtros y revisión general.', True),
                ('Frenos', 'Revisión y reparación del sistema de frenos.', True),
                ('Diagnóstico Electrónico', 'Escaneo y diagnóstico computarizado.', False),
            ]
        ]

        vehiculos = [
            Vehiculo.objects.get_or_create(patente=patente, defaults={
                'marca': marca, 'modelo': modelo, 'anio': anio,
                'propietario': clientes[i]})[0]
            for patente, marca, modelo, anio, i in [
                ('BBCD12', 'Toyota', 'Hilux', 2019, 0),
                ('FGHJ34', 'Mercedes-Benz', 'Sprinter', 2021, 0),
                ('KLPR56', 'Suzuki', 'Swift', 2018, 1),
                ('STVW78', 'Chevrolet', 'Sail', 2016, 2),
            ]
        ]

        for n, (v, c, diag, costo, estado) in enumerate([
            (0, 0, 'Mantención de los 60.000 km solicitada por el cliente.', 89990, 'INGRESADA'),
            (1, 1, 'Ruido al frenar, se revisan pastillas delanteras.', 120000, 'EN_REPARACION'),
            (2, 0, 'Cambio de aceite y filtros realizado sin observaciones.', 55000, 'FINALIZADA'),
            (3, 1, 'Pastillas y discos reemplazados, prueba de ruta correcta.', 185000, 'FINALIZADA'),
            (0, 1, 'Pedal de freno esponjoso, pendiente purga del sistema.', 45000, 'INGRESADA'),
            (2, 1, 'Desgaste de balatas traseras, repuesto solicitado.', 67000, 'EN_REPARACION'),
        ], start=1):
            OrdenTrabajo.objects.get_or_create(folio=f'OT-{n:04d}', defaults={
                'vehiculo': vehiculos[v], 'categoria': categorias[c],
                'diagnostico': diag, 'costo_total': costo, 'estado': estado})

        self.stdout.write(self.style.SUCCESS('Datos de prueba cargados.'))
