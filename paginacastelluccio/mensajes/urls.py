from django.urls import path
from mensajes.views import inbox, enviados, detalle_mensaje, enviar_mensaje

app_name = 'mensajes'

urlpatterns = [
    path('', inbox, name='inbox'),
    path('enviados/', enviados, name='enviados'),
    path('enviar/', enviar_mensaje, name='enviar'),
    path('<int:mensaje_id>/', detalle_mensaje, name='detalle'),
]