# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Estaciones(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombre = models.TextField()
    orden = models.IntegerField()
    latitud = models.DecimalField(max_digits=10, decimal_places=8)
    longitud = models.DecimalField(max_digits=11, decimal_places=8)
    disponible = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'estaciones'


class Unidades(models.Model):
    id = models.BigAutoField(primary_key=True)
    numero_unidad = models.TextField(unique=True)
    latitud = models.DecimalField(max_digits=10, decimal_places=8)
    longitud = models.DecimalField(max_digits=11, decimal_places=8)
    activa = models.BooleanField()

    class Meta:
        managed = False
        db_table = 'unidades'
