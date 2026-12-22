from rest_framework.permissions import BasePermission
from .models import RoleChoices
from rest_framework.permissions import SAFE_METHODS

class IsAdminRole(BasePermission):

    message = "Only administrators can perform this action"

    def has_permission(self, request, view):

        return bool(
            request.user # whether the user exists
            and request.user.is_authenticated # Check authentication
            and request.user.role == RoleChoices.ADMIN # Check the user's role
        ) # Ensures that the permission returns a Boolean value.

class IsParticipantRole(BasePermission):

    message = "Only participants can perform this action"

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role == RoleChoices.PARTICIPANT
        )

# This custom permission is useful when one API view supports both reading and modifying courses.
class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        if not (
            request.user
            and request.user.is_authenticated
        ):
            return False

        if request.method in SAFE_METHODS:
            return request.user.role in [
                RoleChoices.ADMIN,
                RoleChoices.PARTICIPANT
            ]

        return request.user.role == RoleChoices.ADMIN

class CanViewEnrollment(BasePermission):

    message = "You cannot access this enrollment"

    def has_permission(self, request, view):

        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.role in [
                RoleChoices.ADMIN,
                RoleChoices.PARTICIPANT
            ]
            and request.method is SAFE_METHODS
        )

    def has_object_permission(self, request, view,obj): # The obj parameter represents the database record being accessed.

        if request.user.role ==  RoleChoices.ADMIN: # Administrators can view every enrollment.
            return True

        return obj.participant_id == request.user.id # Participants can only view records whose participant ID matches their own user ID.