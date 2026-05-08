from django.shortcuts import get_object_or_404, redirect, render

from .forms import LibroForm
from .models import Libro


def lista_libros(request):
    libros = Libro.objects.all().order_by("id")
    return render(request, "libros/lista.html", {"libros": libros})


def crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_libros")
    else:
        form = LibroForm()
    return render(request, "libros/form.html", {"form": form, "titulo": "Nuevo libro"})


def editar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    if request.method == "POST":
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            return redirect("lista_libros")
    else:
        form = LibroForm(instance=libro)
    return render(request, "libros/form.html", {"form": form, "titulo": "Editar libro"})


def eliminar_libro(request, libro_id):
    libro = get_object_or_404(Libro, id=libro_id)
    if request.method == "POST":
        libro.delete()
        return redirect("lista_libros")
    return render(request, "libros/eliminar.html", {"libro": libro})
