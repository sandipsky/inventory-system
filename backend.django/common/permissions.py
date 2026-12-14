from rest_framework.permissions import BasePermission


class HasOperation(BasePermission):
    """
    Allows the request when the user's role holds the operation the view
    names for this action:

        permission_classes = [IsAuthenticated, HasOperation]
        operations = {'list': 'ViewUnit', 'create': 'CreateUnit', ...}

    A superuser is allowed everything.
    """

    def has_permission(self, request, view):
        if request.user.is_superuser:
            return True
        needed = getattr(view, 'operations', {}).get(view.action)
        role = request.user.role
        if needed is None or role is None or not role.is_active:
            return False
        return role.operations.filter(name=needed).exists()
