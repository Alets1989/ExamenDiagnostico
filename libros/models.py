from django.db import models


class Libro(models.Model):
    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=120)
    anio = models.PositiveIntegerField()
    isbn = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
