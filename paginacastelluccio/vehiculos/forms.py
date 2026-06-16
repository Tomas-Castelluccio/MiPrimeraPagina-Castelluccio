from django import forms


class FormularioCrearAuto(forms.Form):
    marca = forms.CharField(max_length=20)
    modelo = forms.CharField(max_length=30)
    motor = forms.CharField(max_length=20, required=False)
    fecha_fabricacion = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    potencia = forms.IntegerField()
    cilindrada = forms.IntegerField()
    tren_traccion = forms.CharField(max_length=20)
    imagen = forms.ImageField(required=False)


class FormularioModificacionAuto(forms.Form):
    marca = forms.CharField(max_length=20)
    modelo = forms.CharField(max_length=30)
    motor = forms.CharField(max_length=20, required=False)
    fecha_fabricacion = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    potencia = forms.IntegerField()
    cilindrada = forms.IntegerField()
    tren_traccion = forms.CharField(max_length=20)
    imagen = forms.ImageField(required=False)


class FormularioBusquedaAuto(forms.Form):
    marca = forms.CharField(max_length=20, required=False)
    modelo = forms.CharField(max_length=30, required=False)
    