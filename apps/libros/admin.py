from django.contrib import admin
from django.contrib import admin
from .models import Libro

# Registramos el modelo Libro para que aparezca en el admin
admin.site.register(Libro)

