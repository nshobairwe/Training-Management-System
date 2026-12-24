
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.db.models import Q
from django.db import transaction
from django.shortcuts import get_list_or_404

from account.permission import CanViewEnrollment

from .models import Enrollment, EnrollmentStatus, Course
from .serializer import EnrollmentSerializer, CourseSerializer, EnrollmentCreateSerializer, EnrollmentStatusSerializer
from account.models import RoleChoices
from account.permission import (
    IsAdminRole,
    IsParticipantRole,
    CanViewEnrollment
)


class CreateEnrollmentView(APIView):

    permission_classes = [IsParticipantRole]

    @transaction.atomic
    def post(self, request):

        # . Validate incoming data
        serializer = EnrollmentCreateSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        # Retrieve the course ID
        course_id = serializer.validated_data["course_id"]

        # Verify that the course exists and is active
        course =  get_list_or_404(
            Course.objects.select_for_update(),
            id=course_id,
            is_active=True
        )

        # This method tries to find an existing record, and creates one if necessary.
        enrollment, created = Enrollment.objects.get_or_create(
            course=course,
            participant=request.user,
            defaults={
                "status": EnrollmentStatus.PENDING
            }
        )

        if not created:
            return Response(
                {
                    "error": "You have already enrolled in this course"
                }, status=status.HTTP_409_CONFLICT
            )

        return Response(
            EnrollmentSerializer(enrollment).data, # Return the newly created enrollment
            status=status.HTTP_201_CREATED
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

        # Retrieves enrollment records together with their associated courses and participants.
        enrollments = Enrollment.objects.select_related( 
            "course",
            "participant"
        ).all()

        # Filter according to user role, Participants see only their own enrollments, Administrators see all enrollments.
        if request.user.role == RoleChoices.PARTICIPANT:

            enrollments = enrollments.filter(
                participant=request.user
            )

        # Retrieve the status query parameter
        enrollment_status = request.query_params.get(
            "status"
        )

        if enrollment_status is not None:

            if enrollment_status not in EnrollmentStatus.values:

                return Response(
                    {"error": "Invalid enrollment status."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            enrollments = enrollments.filter(
                status=enrollment_status
            )

        serializer = EnrollmentSerializer(
            enrollments,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class UpdateEnrollmentStatusView(APIView):

    # Restrict access to administrators, Participants cannot approve their own enrollments.
    permission_classes = [IsAdminRole]

    @transaction.atomic
    def put(self, request, id):

        serializer = EnrollmentStatusSerializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        new_status = serializer.validated_data["status"] # Retrieve the new status

        # Retrieve and lock the records
        enrollment = get_list_or_404(
            Enrollment,
            id=id
        )

        # Then lock its associated course.
        course = get_list_or_404(
            Course.objects.select_for_update(),
            id=enrollment.course_id
        )

        # Retrieve and lock the enrollment again so we work with its current status
        enrollment = get_list_or_404(
            Enrollment.objects.select_for_update(),
            id=id,
            course=course
        )

        if enrollment.status == new_status:

            return Response(
                EnrollmentSerializer(enrollment).data,
                status=status.HTTP_200_OK
            )

        # Only pending enrollments are eligible for a new decision.
        if enrollment.status != EnrollmentStatus.PENDING:

            return Response(
                {"error": "This enrollment has already been reviewed"},
                status=status.HTTP_409_CONFLICT
            )

        if new_status == EnrollmentStatus.APPROVED:

            if not course.is_active:

                return Response(
                    {"error": "Cannot approve enrollment for inactive course"},
                    status=status.HTTP_409_CONFLICT
                )

            # Count approved participants
            approved_account = course.enrollment.filter(
                status=EnrollmentStatus.APPROVED
            ).count()

            # Check available capacity
            if approved_account >= course.capacity:

                return Response(
                    {"error": "Course capacity has been reached"},
                    status=status.HTTP_409_CONFLICT
                )

            # Updates only the status field.
            enrollment.status = new_status

            enrollment.save(
                update_fields = ["status"]
            )

            return Response(
                EnrollmentSerializer(enrollment).data,
                status=status.HTTP_200_OK
            )

        
class CreateCourseView(APIView):

    permission_classes = [IsAdminRole]

    def post(self, request):

        # Receive the submitted data
        serializer =  CourseSerializer(
            data=request.data
        )

        # This executes the validation we wrote in course serializer
        serializer.is_valid(raise_exception=True)

        # Creates a new Course record and assigns the authenticated administrator as its creator.
        serializer.save(
            created_by=request.user
        )

        # Returns the newly created course in the API response.
        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


class CourseListView(APIView):

    # Allow both roles
    permission_classes = [
        IsAdminRole | IsParticipantRole
    ]

    def get(self, request):

        # Retrieve active courses
        course = Course.objects.filter(
            is_active=True
        ).select_related("created_by")

        search = request.query_params.get("search")

        if search:

            course = course.filter(
                Q(title_icontains=search) |
                Q(description_icontains=search)
            )

            min_capacity = request.query_params.get(
                "min_capacity"
            )

            if min_capacity is not None:

                try:
                    min_capacity = int(min_capacity)

                    if min_capacity < 1:
                     raise ValueError

                except ValueError:
                        return Response(
                            {"error": "Minimum capacity must be a positive integer"},
                            status=status.HTTP_400_BAD_REQUEST
                        )

                course = course.filter(
                    capacity_gte=min_capacity
                )

        serializer = CourseSerializer(
            course,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class CourseDetailView(APIView):

    permission_classes = [
        IsAdminRole | IsParticipantRole
    ]

    def get(self, request, id):

        # This retrieves a course with the specified ID that is still active.
        course = get_list_or_404(
            Course,
            id=id,
            is_active=True
        )

        serializer = CourseSerializer(course)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class UpdateCourseView(APIView):

    permission_classes = [IsAdminRole]

    def put(self, request, id):
        return self.update_course(request, id, partial=False)

    def patch(self, request, id):
        return self.update_course(request, id, partial=True)

    @transaction.atomic
    def update_course(self, request, id, partial):

        course = get_list_or_404(
            Course.objects.select_for_update(),
            id=id,
            is_active=True
        )

        # Pass an existing object to the serializer
        serializer = CourseSerializer(
            course,
            data=request.data,
            partial=partial
        )

        serializer.is_valid(raise_exception=True)

        # Counts the approved enrollments for the selected course.
        approve_count = course.enrollments.filter(
            status=EnrollmentStatus.APPROVED
        ).count()

        # Retrieves the submitted capacity or uses the existing capacity if none was provided.
        new_capacity = serializer.validated_data.get(
            "capacity",
            course.capacity
        )

        if new_capacity < approve_count:
            return Response(
                {
                    "error": "Capacity cannot be less than approves enrollments."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

class DeleteCourseView(APIView):

    permission_classes = [IsAdminRole]

    @transaction.atomic
    def delete(self, request, id):

        course = get_list_or_404(
            Course.objects.select_for_update(),
            id=id,
            is_active=True
        )

        course.is_active = False

        course.save(
            update_fields=["is_active"]
        )

        return Response(
            status=status.HTTP_203_NO_CONTENT
        )

