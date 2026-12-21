from rest_framework import serializers
from .models import Estacion, Unidad


class EstacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estacion
        fields = '__all__'

    def validate_nombre(self, value):
        value = value.strip()
        qs = Estacion.objects.filter(nombre__iexact=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Ya existe una parada con ese nombre.")
        return value

    def validate_orden(self, value):
        qs = Estacion.objects.filter(orden=value)
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError("Ya existe una parada con ese número de orden.")
        return value


class UnidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unidad
        fields = '__all__'