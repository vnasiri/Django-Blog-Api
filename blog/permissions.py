from rest_framework import permissions
from .models import Post



class IsAdminOrIsAuthenticated(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return bool(request.user)
        return bool(request.user and request.user.is_staff)

    # Strongly Advised to set both
    def has_object_permission(self, request, view, obj):
        return super().has_object_permission(request, view, obj)



class IsAuthorOrReadOnly(permissions.BasePermission):
    """
    Custom permission: Only allow authors to edit their own posts.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        else:
            return obj.author.id == request.user.id