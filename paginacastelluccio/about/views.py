from django.shortcuts import render
from datetime import datetime


def about(request):
    fecha_hora = datetime.now()
    return render(request, 'about.html', {'fecha_hora': fecha_hora})
