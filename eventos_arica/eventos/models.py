from django.db import models

class Eventos(models.Model):
    nombre = models.CharField(max_length=100)
    ubicacion = models.CharField(max_length=100)
    fecha = models.DateField(blank=False, null=False)
    descripcion = models.TextField(max_length=200)

    def __str__(self):
        return self.nombre