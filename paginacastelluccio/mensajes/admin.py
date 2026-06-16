from django.contrib import admin
from mensajes.models import Mensaje


@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'timestamp', 'leido')
    list_filter = ('leido', 'timestamp')
    search_fields = ('sender__username', 'receiver__username', 'body')