from django import forms

from .models import Libro


class LibroForm(forms.ModelForm):
    class Meta:
        model = Libro
        fields = ["titulo", "autor", "anio", "isbn"]
        widgets = {
            "titulo": forms.TextInput(attrs={"placeholder": "Ej. Cien anios de soledad"}),
            "autor": forms.TextInput(attrs={"placeholder": "Ej. Gabriel Garcia Marquez"}),
            "anio": forms.NumberInput(attrs={"min": "0", "placeholder": "Ej. 1967"}),
            "isbn": forms.TextInput(attrs={"placeholder": "Ej. 9780307474728"}),
        }
