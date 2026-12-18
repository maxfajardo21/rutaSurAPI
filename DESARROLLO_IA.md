Registro de Desarrollo Asistido por IA — RutaSur API

1. Resumen
Este documento registra los puntos clave en los que se utilizo IA como apoyo técnico durante el desarrollo, depuración y validación de 'RutaSur API' (Django, Django REST Framework, MySQL y JWT).

2. Problemas y decisiones tecnicas apoyadas con IA
-Configuración y autenticación JWT: apoyo en la configuración de la API con DRF, conexión a MySQL y uso de tokens JWT (`POST /api/token/` y cabecera `Bearer`) para proteger y probar los endpoints.
-Resolución de errores y validaciones: diagnóstico de errores durante el desarrollo y pruebas (como migraciones/campos, referencias entre modelos y respuestas `400 Bad Request` al enviar datos inválidos o valores fuera de las opciones permitidas).
-Cobertura de pruebas CRUD: definición de casos de prueba para 'clientes', 'categorias', 'vehiculos' y 'ordenes' cubriendo respuestas exitosas (`200` / `201`), validaciones (`400`) y recursos inexistentes (`404`).
-Preparación de entrega y repositorio: organización de documentación, respaldo de base de datos (`bbdd.sql`), exportación de la colección y cuidado de variables de entorno (`.env` / `.env.example`).

3. Verificacion manual
Todas las configuraciones, consultas a la base de datos y peticiones a la API fueron ejecutadas y comprobadas manualmente en el entorno local antes de la entrega final.
