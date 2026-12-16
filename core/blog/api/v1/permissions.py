from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom object-level permission.

    Allows read-only access to all users.
    Only the author of an object can update or delete it.
    """
    def has_object_permission(self, request, view, obj):

        # Allow safe methods such as GET, HEAD, and OPTIONS.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Only the author can modify or delete the object.
        return obj.author == request.user