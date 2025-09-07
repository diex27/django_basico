from django.db import models
from apps.autores.models import Autor  # importamos para la relación

# Tabla: libros_libro
class Libro(models.Model):
    titulo = models.CharField(max_length=200)        # texto corto
    descripcion = models.TextField(blank=True)       # texto largo (opcional)
    fecha_publicacion = models.DateField(null=True, blank=True)  # opcional
    disponible = models.BooleanField(default=True)   # True/False
    # ForeignKey = muchos libros pueden tener el mismo autor
    autor = models.ForeignKey(
        Autor,
        on_delete=models.CASCADE,    # si borro el Autor, se borran sus libros
        related_name='libros'        # permite: autor.libros.all() devuelve todos los libros relacionados al autor
    )

    def __str__(self):
        return self.titulo
