from django.db import models

# Tabla: autores_autor
class Autor(models.Model):
    # CharField = texto corto (requiere max_length)
    nombre = models.CharField(max_length=100)        # ej.: "Jorge Luis"
    apellido = models.CharField(max_length=100)      # ej.: "Borges"
    # DateField = fecha; null/blank True => es opcional
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self):
        # Cómo se mostrará en admin/listados
        return f"{self.nombre} {self.apellido}"
