from django.db import models

class Auto(models.Model):
    marca = models.CharField(max_length=20)
    modelo = models.CharField(max_length=30)
    motor = models.CharField(max_length=20, default='')
    fecha_fabricacion = models.DateField()
    potencia = models.IntegerField(default=0)
    cilindrada = models.IntegerField(default=0)
    tren_traccion = models.CharField(max_length=20, default='')
    imagen = models.ImageField(upload_to='autos', null=True, blank=True)

    def __str__(self):
        return f'Auto: {self.marca} {self.modelo}'