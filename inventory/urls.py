from django.urls import path
from inventory.views import listado_productos, crear_producto, editar_producto, editar_via_template,borrar_registro, crear_categoria, crear_etiqueta

urlpatterns = [
    path('listado/', listado_productos, name='listado_productos'),
    path('crear/', crear_producto, name='crear_producto'),
    path('editar/<id>',editar_producto, name='editar_producto'),
    path('templateeditar/<id>',editar_via_template, name='editar_template'),
    path('eliminar/<id>', borrar_registro, name='eliminar_registro'),
    path('categorias/',crear_categoria,name='crear_categoria'),
    path('etiquetas/',crear_etiqueta,name='crear_etiqueta')
]