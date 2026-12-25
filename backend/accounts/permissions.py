
from rest_framework.permissions import BasePermission


class IsCompanyAdmin(BasePermission):
    """
    Allow access only to Admin users.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role == 'ADMIN'
        )
class IsCompanyManager(BasePermission):
    """
    Allow access to Admin and Manager users.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role in ['ADMIN', 'MANAGER']
        )


class IsCompanyStaff(BasePermission):
    """
    Allow access to all company members.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and hasattr(request.user, 'profile')
            and request.user.profile.role in ['ADMIN', 'MANAGER', 'STAFF']
        )
class IsAdminOrManagerForWrite(BasePermission):
    """
    Allow all company members to view.
    Only Admin and Manager can create, update or delete.
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        if not hasattr(request.user, 'profile'):
            return False

        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return request.user.profile.role in [
                'ADMIN', 'MANAGER', 'STAFF'
            ]

        return request.user.profile.role in ['ADMIN', 'MANAGER']