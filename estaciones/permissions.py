from rest_framework import permissions

class EsAdminYDuenoOReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # Cualquier usuario logueado puede hacer GET (ver paradas)
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        # Solo administradores pueden hacer POST, PUT, DELETE
        return request.user and request.user.is_authenticated and request.user.is_staff

    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        # Permiso de dueño: solo quien creó la estación (o un superuser) puede modificarla/borrarla
        return obj.creado_por == request.user or request.user.is_superuser