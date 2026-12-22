from django.urls import path
from apps.usuarios.controllers import login_view, registro_view
from .controllers import (
    EstacionListCreateView,
    EstacionDetailView,
    UnidadListCreateView,
    UnidadDetailView,
)

urlpatterns = [
    path('usuarios/login/', login_view, name='login'),
    path('usuarios/registro/', registro_view, name='registro'),
    path('estaciones/', EstacionListCreateView.as_view(), name='estaciones-list-create'),
    path('estaciones/<int:id>/', EstacionDetailView.as_view(), name='estaciones-detail'),
    path('unidades/', UnidadListCreateView.as_view(), name='unidades-list-create'),
    path('unidades/<int:id>/', UnidadDetailView.as_view(), name='unidades-detail'),
]