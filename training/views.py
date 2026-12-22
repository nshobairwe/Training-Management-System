from django.shortcuts import get_list_or_404
from rest_framework.views import APIView
from rest_framework.response import Response

from account.permission import CanViewEnrollment

from .models import Enrollment
from .serializer import EnrollmentSerializer
from account.models import RoleChoices
from account.permission import (
    IsAdminRole,
    IsParticipantRole
)

class EnrollmentDetailView(APIView):

    permission_classes = [CanViewEnrollment]

    def get(self, request, id):

        enrollment = get_list_or_404(
            Enrollment,
            id=id
        )

        self.check_object_permissions(
            request,
            enrollment
        )

        serializer = EnrollmentSerializer(enrollment)

        return Response(serializer.data)


class EnrollmentListView(APIView):

    permission_classes = [
        IsAdminRole | IsParticipantRole
    ]

    def get(self, request):

        if request.user.role == RoleChoices.ADMIN:

            enrollments = Enrollment.objects.all()

        else:

            enrollments = Enrollment.objects.filter(
                participant = request.user
            )

            serializer = EnrollmentSerializer(
                enrollments,
                many=True
            )

            return Response(serializer.data)