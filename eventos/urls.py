from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_eventos, name='lista_eventos'),
    path('evento/<int:pk>/', views.detalle_evento, name='detalle_evento'),
    path('evento/nuevo/', views.crear_evento, name='crear_evento'),
    path('evento/<int:pk>/editar/', views.editar_evento, name='editar_evento'),
    path('evento/<int:pk>/eliminar/', views.eliminar_evento, name='eliminar_evento'),
    path('registro/nuevo/', views.registrar_en_evento, name='registrar_en_evento'),
    path('registro/<int:pk>/eliminar/', views.eliminar_registro, name='eliminar_registro'),
    path('usuario/nuevo/', views.crear_usuario, name='crear_usuario'),
]