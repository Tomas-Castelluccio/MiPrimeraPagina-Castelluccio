from django.contrib import admin
from usuarios.models import InfoExtra


@admin.register(InfoExtra)
class InfoExtraAdmin(admin.ModelAdmin):
    list_display = ('user', 'fecha_nacimiento')
    search_fields = ('user__username',)