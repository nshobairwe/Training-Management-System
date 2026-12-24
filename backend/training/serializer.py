from rest_framework import serializers
from account.serializer import UserSerializer
from .models import Course, Enrollment, EnrollmentStatus

# Create, retrieve and update courses
class CourseSerializer(serializers.ModelSerializer):

    created_by = UserSerializer(read_only=True)

    class Meta:
        model = Course
        fields = [
            "id",
            "title",
            "description",
            "start_date",
            "end_date",
            "capacity",
            "created_at",
            "is_active"
        ]

        read_only_fields = [
            "id",
            "created_at",
            "is_active"
        ]

    def validate_capacity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Capacity must be greater than zero"
            )

        return value

    def validate(self, data):

        start_date = data.get(
            "start_date",
            getattr(self.instance, "start_date", None)
        )

        end_date = data.get(
            "end_date",
            getattr(self.instance, "end_date", None)
        )

        if end_date < start_date:
            raise serializers.ValidationError({
                "end_date": "End date cannot be before start date."
            })

        return data

# Display enrollment information
class EnrollmentSerializer(serializers.ModelSerializer):

    participant = UserSerializer(read_only=True)

    course_id = serializers.IntegerField(read_only=True)

    course_title = serializers.CharField(
        source="course.title", # The source parameter allows us to retrieve information from a related model.
        read_only=True
    )

    class Meta:
        model = Enrollment
        fields = [
            "id",
            "participant",
            "course_id",
            "course_title",
            "status",
            "registered_at"
        ]

        read_only_fields = fields

# Validate course enrollment requests
class EnrollmentCreateSerializer(serializers.Serializer):

    course_id = serializers.IntegerField(
        min_value=1
    )

# Validate enrollment status changes
class EnrollmentStatusSerializer(serializers.Serializer):

    status = serializers.ChoiceField(
        # Only APPROVED and REJECTED can be submitted to the review API
        choices = [
            (EnrollmentStatus.APPROVED, "Approved"),
            (EnrollmentStatus.REJECTED, "Rejected")
        ]
    )