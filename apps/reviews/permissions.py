from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Allows access only to owner of object or admin users.
    """
    def has_object_permission(self, request, view, obj):
        return obj.user == request.user or request.user.role == 'admin'
