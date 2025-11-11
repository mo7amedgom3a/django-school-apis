from rest_framework.permissions import BasePermission


class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user 
            and request.user.is_authenticated 
            and request.user.groups.filter(name="Student").exists()
        )


class IsTeacher(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user 
            and request.user.is_authenticated 
            and request.user.groups.filter(name="Teacher").exists()
        )


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user 
            and request.user.is_authenticated 
            and request.user.groups.filter(name="Admin").exists()
        )
class IsOwner(BasePermission):
    """
    Ensures a user can access ONLY their own object.
    Works for retrieve, update, partial_update, destroy.
    """

    def has_object_permission(self, request, view, obj):
        return obj.id == request.user.id