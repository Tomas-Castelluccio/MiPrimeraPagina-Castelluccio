from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from mensajes.models import Mensaje
from mensajes.forms import FormularioEnvioMensaje


@login_required
def inbox(request):
    mensajes = Mensaje.objects.filter(receiver=request.user).order_by('-timestamp')
    return render(request, 'mensajes/inbox.html', {'mensajes': mensajes})


@login_required
def enviados(request):
    mensajes = Mensaje.objects.filter(sender=request.user).order_by('-timestamp')
    return render(request, 'mensajes/enviados.html', {'mensajes': mensajes})


@login_required
def detalle_mensaje(request, mensaje_id):
    mensaje = get_object_or_404(Mensaje, id=mensaje_id)
    if mensaje.receiver == request.user:
        mensaje.leido = True
        mensaje.save()
    elif mensaje.sender != request.user:
        return redirect('mensajes:inbox')
    return render(request, 'mensajes/detalle.html', {'mensaje': mensaje})


@login_required
def enviar_mensaje(request):
    if request.method == 'POST':
        formulario = FormularioEnvioMensaje(request.POST)
        if formulario.is_valid():
            data = formulario.cleaned_data
            try:
                destinatario = User.objects.get(username=data['destinatario'])
            except User.DoesNotExist:
                return render(request, 'mensajes/enviar.html', {
                    'formulario': formulario,
                    'error': 'No existe un usuario con ese nombre.'
                })
            Mensaje.objects.create(
                sender=request.user,
                receiver=destinatario,
                body=data['cuerpo']
            )
            return redirect('mensajes:enviados')
    else:
        formulario = FormularioEnvioMensaje()
    return render(request, 'mensajes/enviar.html', {'formulario': formulario})