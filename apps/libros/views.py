from django.shortcuts import render
from apps.libros.models import Libro

# Vista basada en función (FBV)
def lista_libros(request):
    # 1) Consulto todos los libros
    libros = Libro.objects.select_related('autor').all()
    # 2) Armo el contexto (lo que le paso al template)
    context = {
        "libros": libros
    }
    # 3) Renderizo el HTML con esos datos
    return render(request, "libros/lista.html", context)
