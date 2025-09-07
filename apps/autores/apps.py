from django.apps import AppConfig

class AutoresConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.autores'       # 👈 ruta completa del paquete
    verbose_name = 'Autores'    # (opcional, solo para admin)
