from django import forms


class FormularioEnvioMensaje(forms.Form):
    destinatario = forms.CharField(label="Nombre de usuario", max_length=150)
    cuerpo = forms.CharField(label="Mensaje", widget=forms.Textarea)