from django.shortcuts import render
from datetime import datetime

from django.shortcuts import render
from django.http import HttpResponse
from django.template import Template, Context, loader

# Create your views here.

def home(request):
    fecha_hora = datetime.now()
    return render(request, 'principal.html', {'fecha_hora': fecha_hora})

def vista2(request):
    
    listado = list(range(1, 11))
    
    return render(request, 'inicio/condicionales_y_bucles.html', {'datos': listado})
