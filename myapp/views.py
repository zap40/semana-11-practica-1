from django.shortcuts import render
from django.views.generic import ListView
from .models import Producto  # <-- Importamos nuestro modelo real

# 1. Vista Basada en Función (FBV)
def home(request):
    contexto = {
        'titulo_pagina': 'Inicio - Sistema de Catálogo UNCP',
        'mensaje_bienvenida': 'Bienvenidos a la plataforma de Desarrollo Web Fullstack.'
    }
    return render(request, 'myapp/home.html', contexto)

# 2. Vista Basada en Clase (CBV) conectada al ORM
class ProductoListView(ListView):
    model = Producto  # <-- Le indicamos a la CBV qué modelo consultar
    template_name = 'myapp/catalogo.html'
    # Django automáticamente hace un 'Producto.objects.all()' y lo guarda en 'object_list'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo_pagina'] = 'Catálogo de Productos Real'
        return context