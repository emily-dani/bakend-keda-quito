from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from ..permissions import EsAdminYDuenoOReadOnly
from ..serializers import UnidadSerializer
from ..services.unidad_service import UnidadService


class UnidadListCreateView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]
    service_class = UnidadService

    def get_service(self):
        return self.service_class()

    def get(self, request):
        unidades = self.get_service().obtener_unidades(es_admin=request.user.is_staff)
        return Response(UnidadSerializer(unidades, many=True).data)

    def post(self, request):
        serializer = UnidadSerializer(data=request.data)
        if serializer.is_valid():
            unidad = self.get_service().registrar_unidad(serializer.validated_data, request.user)
            return Response(UnidadSerializer(unidad).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UnidadDetailView(APIView):
    permission_classes = [EsAdminYDuenoOReadOnly]
    service_class = UnidadService

    def get_service(self):
        return self.service_class()

    def put(self, request, id):
        service = self.get_service()
        unidad = service.obtener_por_id(id)
        if not unidad:
            return Response({'error': 'Unidad no encontrada.'}, status=status.HTTP_404_NOT_FOUND)
        serializer = UnidadSerializer(unidad, data=request.data)
        if serializer.is_valid():
            unidad = service.actualizar_unidad(id, serializer.validated_data)
            return Response(UnidadSerializer(unidad).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id):
        try:
            self.get_service().borrar_unidad(id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except LookupError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
        except PermissionError as e:
            return Response({'error': str(e)}, status=status.HTTP_403_FORBIDDEN)
