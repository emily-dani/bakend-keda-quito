from django.db import models

class Estacion(models.Model):
    nombre = models.CharField(max_length=100)
    orden = models.IntegerField()
    latitud = models.DecimalField(max_digits=10, decimal_places=8)
    longitud = models.DecimalField(max_digits=11, decimal_places=8)
    disponible = models.BooleanField(default=True)

    class Meta:
        db_table = 'estaciones'
        managed = False  
        
    def __str__(self):
        return self.nombre


class Unidad(models.Model):
    numero_unidad = models.CharField(max_length=50)
    latitud = models.DecimalField(max_digits=10, decimal_places=8)
    longitud = models.DecimalField(max_digits=11, decimal_places=8)
    activa = models.BooleanField(default=True)

    class Meta:
        db_table = 'unidades'
        managed = False

    def __str__(self):
        return self.numero_unidad