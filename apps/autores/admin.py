from django.contrib import admin
from django.contrib import admin
from .models import Autor

# Registramos el modelo Autor para que aparezca en el admin
admin.site.register(Autor)

