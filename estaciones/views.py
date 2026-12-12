from rest_framework import generics
from .models import Estaciones, Unidades
from .serializers import EstacionSerializer, UnidadSerializer
from .permissions import IsAdminOrReadOnly

class EstacionListCreateView(generics.ListCreateAPIView):
    queryset = Estaciones.objects.all().order_by('orden')
    serializer_class = EstacionSerializer
    permission_classes = [IsAdminOrReadOnly]

class EstacionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Estaciones.objects.all()
    serializer_class = EstacionSerializer
    lookup_field = 'id'
    permission_classes = [IsAdminOrReadOnly]

class UnidadListCreateView(generics.ListCreateAPIView):
    serializer_class = UnidadSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        if self.request.user.is_staff:
            return Unidades.objects.all()
        return Unidades.objects.filter(activa=True)

class UnidadDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Unidades.objects.all()
    serializer_class = UnidadSerializer
    lookup_field = 'id'
    permission_classes = [IsAdminOrReadOnly]