from rest_framework import serializers
from .models import Estaciones, Unidades

class EstacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estaciones
        fields = '__all__'

class UnidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unidades
        fields = '__all__'