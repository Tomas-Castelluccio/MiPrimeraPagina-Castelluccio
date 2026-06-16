from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UserChangeForm, PasswordChangeForm
from django.contrib.auth.models import User
from django import forms

class FormularioDeAutenticacion(AuthenticationForm):
    username = forms.CharField(label="Nombre Usuario")
    password = forms.CharField(label="Contrasenia", widget=forms.PasswordInput)
    
class FormularioCreacion(UserCreationForm):
    password1 = forms.CharField(label="Contrasenia", widget=forms.PasswordInput())
    password2 = forms.CharField(label="Repetir Contrasenia", widget=forms.PasswordInput())
    
    
    class Meta:
        model = User
        fields = [
            'username', 
            'email', 

            'password1', 
            'password2'
        ]
        labels = {
            'username': 'Nombre de ususario', 

            'email': 'Email',
        }

        help_texts = { key: '' for key in fields }
        
class FormularioEdicion(UserChangeForm):
    password = None
    fecha_nacimiento = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    avatar = forms.ImageField(required=False)
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'fecha_nacimiento', 'avatar']
        labels = {
            'first_name': 'Nombre', 
            'last_name': 'Apellido', 
            'email': 'Email',
        }
        
        
class CambiarContraseniaFormulario(PasswordChangeForm):
    old_password = forms.CharField(label="Vieja Contrasenia", widget=forms.PasswordInput())
    new_password1 = forms.CharField(label="Nueva Contrasenia", widget=forms.PasswordInput())
    new_password2 = forms.CharField(label="Repetir Nueva Contrasenia", widget=forms.PasswordInput())


class FormularioCrearUsuario(forms.Form):
    username = forms.CharField(label="Nombre de usuario", max_length=150)
    email = forms.EmailField(label="Email", required=False)
    password1 = forms.CharField(label="Contraseña", widget=forms.PasswordInput())
    password2 = forms.CharField(label="Repetir contraseña", widget=forms.PasswordInput())

    def clean(self):
        data = super().clean()
        if data.get('password1') != data.get('password2'):
            raise forms.ValidationError("Las contraseñas no coinciden")
        return data

    def save(self):
        from django.contrib.auth.models import User
        data = self.cleaned_data
        user = User.objects.create_user(
            username=data['username'],
            email=data.get('email', ''),
            password=data['password1']
        )
        return user


class FormularioModificacionUsuario(forms.Form):
    username = forms.CharField(label="Nombre de usuario", max_length=150)
    email = forms.EmailField(label="Email", required=False)
    first_name = forms.CharField(label="Nombre", max_length=30, required=False)
    last_name = forms.CharField(label="Apellido", max_length=30, required=False)
    is_active = forms.BooleanField(label="Activo", required=False)


class FormularioBusquedaUsuario(forms.Form):
    username = forms.CharField(label="Nombre de usuario", max_length=150, required=False)
    email = forms.EmailField(label="Email", required=False)
    