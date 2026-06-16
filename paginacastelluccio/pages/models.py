from django.db import models
from datetime import date


class Page(models.Model):
    titulo = models.CharField(max_length=100)
    contenido = models.TextField()
    fecha_creacion = models.DateField(default=date.today)
    imagen = models.ImageField(upload_to='pages', null=True, blank=True)

    def __str__(self):
        return f'Page: {self.titulo}'
