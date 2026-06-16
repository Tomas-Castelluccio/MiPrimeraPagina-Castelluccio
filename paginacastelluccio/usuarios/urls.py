from django.urls import path
from usuarios.views import iniciar_sesion, registro, perfil, editar_perfil, CambioContrasenia, listado_usuarios, crear_usuario, detalle_usuario, eliminar_usuario, modificar_usuario
from django.contrib.auth.views import LogoutView

app_name = 'usuarios'

urlpatterns = [
    path('iniciar-sesion/', iniciar_sesion, name='iniciar_sesion'),
    path('registrarse/', registro, name='registro'),
    path('perfil/', perfil, name='perfil'),
    path('perfil/editar/', editar_perfil, name='editar_perfil'),
    path('perfil/editar/contrasenia/', CambioContrasenia.as_view(), name='cambio_contrasenia'),
    path('cerrar-sesion/', LogoutView.as_view(template_name='usuarios/cerrar_sesion.html'), name='cerrar_sesion'),
    path('', listado_usuarios, name='listado'),
    path('crear/', crear_usuario, name='crear'),
    path('<identificador>/', detalle_usuario, name='detalle'),
    path('<identificador>/eliminar/', eliminar_usuario, name='eliminar'),
    path('<identificador>/modificar/', modificar_usuario, name='modificar'),
]
