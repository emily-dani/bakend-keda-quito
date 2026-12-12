from django.urls import path
from usuarios.views import login_view, registro_view
from .views import (
    EstacionListCreateView,
    EstacionDetailView,
    UnidadListCreateView,
    UnidadDetailView,
)

urlpatterns = [
    path('login/', login_view, name='api-login'),
    path('registro/', registro_view, name='api-registro'),
    path('estaciones/', EstacionListCreateView.as_view(), name='estacion-list-create'),
    path('estaciones/<int:id>/', EstacionDetailView.as_view(), name='estacion-detail'),
    path('unidades/', UnidadListCreateView.as_view(), name='unidad-list-create'),
    path('unidades/<int:id>/', UnidadDetailView.as_view(), name='unidad-detail'),
]