from django.db import models
from django.contrib.auth.models import User


class Mensaje(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_enviados')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mensajes_recibidos')
    body = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    leido = models.BooleanField(default=False)

    def __str__(self):
        return f"De {self.sender} para {self.receiver}: {self.body[:50]}"