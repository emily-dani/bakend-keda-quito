from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .permissions import EsAdminYDuenoOReadOnly
from .serializers import EstacionSerializer, UnidadSerializer
from .services import EstacionService, UnidadService


class EstacionListCreateView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]

    def get(self, request):
        estaciones = EstacionService().obtener_estaciones()
        return Response(EstacionSerializer(estaciones, many=True).data)

    def post(self, request):
        serializer = EstacionSerializer(data=request.data)
        if serializer.is_valid():
            try:
                estacion = EstacionService().registrar_estacion(serializer.validated_data, request.user)
                return Response(EstacionSerializer(estacion).data, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EstacionDetailView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]

    def put(self, request, id):
        estacion = EstacionService().repository.obtener_por_id(id)
        if not estacion:
            return Response({'error': 'Estación no encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EstacionSerializer(estacion, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            EstacionService().borrar_estacion(id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except LookupError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except PermissionError as e:
            return Response({'error': str(e)}, status=status.HTTP_403_FORBIDDEN)


class UnidadListCreateView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]

    def get(self, request):
        unidades = UnidadService().obtener_unidades(es_admin=request.user.is_staff)
        return Response(UnidadSerializer(unidades, many=True).data)

    def post(self, request):
        serializer = UnidadSerializer(data=request.data)
        if serializer.is_valid():
            unidad = UnidadService().registrar_unidad(serializer.validated_data, request.user)
            return Response(UnidadSerializer(unidad).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UnidadDetailView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]

    def put(self, request, id):
        unidad = UnidadService().repository.obtener_por_id(id)
        if not unidad:
            return Response({'error': 'Unidad no encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UnidadSerializer(unidad, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            UnidadService().borrar_unidad(id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except LookupError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except PermissionError as e:
            return Response({'error': str(e)}, status=status.HTTP_403_FORBIDDEN)