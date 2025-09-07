from django.apps import AppConfig

class LibrosConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.libros'        # 👈 ruta completa del paquete
    verbose_name = 'Libros'     # (opcional)
