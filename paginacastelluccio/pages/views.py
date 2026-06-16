from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, DeleteView, UpdateView
from pages.models import Page
from django.urls import reverse_lazy
from pages.forms import ModificarPageFormulario, BuscarPage
from django.contrib.auth.mixins import LoginRequiredMixin


class ListaPages(ListView):
    model = Page
    template_name = "pages/lista.html"
    context_object_name = 'pages'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["formulario"] = BuscarPage()
        return context

    def get_queryset(self):
        pages = super().get_queryset()
        formulario = BuscarPage(self.request.GET)
        if formulario.is_valid():
            titulo_a_buscar = formulario.cleaned_data.get('titulo')
            pages = pages.filter(titulo__icontains=titulo_a_buscar)
        return pages


class CrearPage(LoginRequiredMixin, CreateView):
    model = Page
    template_name = "pages/crear.html"
    fields = ['titulo', 'contenido', 'imagen']
    success_url = reverse_lazy("pages:pages")

    def form_valid(self, form):
        from datetime import date
        form.instance.fecha_creacion = date.today()
        return super().form_valid(form)


class ModificarPage(LoginRequiredMixin, UpdateView):
    model = Page
    template_name = "pages/modificar.html"
    form_class = ModificarPageFormulario
    success_url = reverse_lazy("pages:pages")


class BorrarPage(LoginRequiredMixin, DeleteView):
    model = Page
    template_name = "pages/borrar.html"
    success_url = reverse_lazy("pages:pages")


class DetallePage(DetailView):
    model = Page
    template_name = "pages/detalle.html"
