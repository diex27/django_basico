from django.urls import path
from .views import lista_libros

app_name = "libros"  # namespace opcional, útil en proyectos grandes

urlpatterns = [
    path("", lista_libros, name="lista"),  # /libros/ → muestra la lista
]
