import os
import time
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from apps.estaciones.models import Estacion, Unidad


def interpolar(p1, p2, t):
    return p1 + (p2 - p1) * t


def correr_simulacion():
    print("🚌 Iniciando simulación en tiempo real de unidades Ecovía...")
    progreso = {}  # {unidad_id: (indice_estacion, t_entre_0_y_1, direccion)}

    while True:
        estaciones = list(Estacion.objects.filter(disponible=True).order_by("orden"))
        unidades = list(Unidad.objects.filter(activa=True))

        if len(estaciones) < 2 or not unidades:
            print("Esperando al menos 2 estaciones disponibles y 1 unidad activa...")
            time.sleep(3)
            continue

        for idx_u, unidad in enumerate(unidades):
            if unidad.id not in progreso:
                # Distribuye las unidades en distintos puntos de la ruta al iniciar
                inicio_idx = idx_u % (len(estaciones) - 1)
                progreso[unidad.id] = [inicio_idx, 0.0, 1]

            indice, t, direccion = progreso[unidad.id]

            # Asegura índices válidos si se agregaron/eliminaron paradas
            if indice >= len(estaciones) - 1:
                indice = len(estaciones) - 2
                direccion = -1
            elif indice < 0:
                indice = 0
                direccion = 1

            est_actual = estaciones[indice]
            est_siguiente = estaciones[indice + direccion]

            # Avanza un 15% del tramo cada 3 segundos
            t += 0.15
            if t >= 1.0:
                t = 0.0
                indice += direccion
                if indice >= len(estaciones) - 1:
                    indice = len(estaciones) - 1
                    direccion = -1
                elif indice <= 0:
                    indice = 0
                    direccion = 1
                est_actual = estaciones[indice]
                est_siguiente = estaciones[indice + direccion]

            nueva_lat = interpolar(float(est_actual.latitud), float(est_siguiente.latitud), t)
            nueva_lng = interpolar(float(est_actual.longitud), float(est_siguiente.longitud), t)

            unidad.latitud = round(nueva_lat, 6)
            unidad.longitud = round(nueva_lng, 6)
            unidad.save(update_fields=["latitud", "longitud"])

            progreso[unidad.id] = [indice, t, direccion]
            print(f"  -> {unidad.numero_unidad}: ({unidad.latitud}, {unidad.longitud}) rumbo a {est_siguiente.nombre}")

        time.sleep(3)


if __name__ == "__main__":
    correr_simulacion()