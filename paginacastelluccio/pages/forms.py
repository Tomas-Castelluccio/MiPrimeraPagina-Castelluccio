from django import forms
from pages.models import Page


class ModificarPageFormulario(forms.ModelForm):
    class Meta:
        model = Page
        fields = "__all__"
        widgets = {
            'fecha_creacion': forms.DateInput(attrs={'type': 'date'})
        }


class BuscarPage(forms.Form):
    titulo = forms.CharField(max_length=100, required=False)
