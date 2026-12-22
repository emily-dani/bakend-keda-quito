from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from ..permissions import EsAdminYDuenoOReadOnly
from ..serializers import EstacionSerializer
from ..services.estacion_service import EstacionService


class EstacionListCreateView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]
    service_class = EstacionService

    def get_service(self):
        return self.service_class()

    def get(self, request):
        estaciones = self.get_service().obtener_estaciones()
        return Response(EstacionSerializer(estaciones, many=True).data)

    def post(self, request):
        serializer = EstacionSerializer(data=request.data)
        if serializer.is_valid():
            try:
                estacion = self.get_service().registrar_estacion(serializer.validated_data, request.user)
                return Response(EstacionSerializer(estacion).data, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EstacionDetailView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]
    service_class = EstacionService

    def get_service(self):
        return self.service_class()

    def put(self, request, id):
        service = self.get_service()
        estacion = service.obtener_por_id(id)
        if not estacion:
            return Response({'error': 'Estación no encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EstacionSerializer(estacion, data=request.data)
        if serializer.is_valid():
            estacion = service.actualizar_estacion(id, serializer.validated_data)
            return Response(EstacionSerializer(estacion).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            self.get_service().borrar_estacion(id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except LookupError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except PermissionError as e:
            return Response({'error': str(e)}, status=status.HTTP_403_FORBIDDEN)

