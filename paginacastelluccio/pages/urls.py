from django.urls import path
from pages.views import ListaPages, CrearPage, ModificarPage, BorrarPage, DetallePage

app_name = 'pages'

urlpatterns = [
    path('', ListaPages.as_view(), name='pages'),
    path('crear/', CrearPage.as_view(), name='crear_page'),
    path('<pk>/', DetallePage.as_view(), name='detalle_page'),
    path('<pk>/borrar/', BorrarPage.as_view(), name='borrar_page'),
    path('<pk>/modificar/', ModificarPage.as_view(), name='modificar_page'),
]
