from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Allows access only to owner of object or admin users.
    """
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user or request.user.role == 'admin'


class IsAdminUser(permissions.BasePermission):
    """
    Allows access only to admin users.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'
