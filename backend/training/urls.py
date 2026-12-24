from django.urls import path

from .views import (
    EnrollmentListView,
    EnrollmentDetailView,
    CreateCourseView,
    CourseListView,
    CourseDetailView,
    UpdateCourseView,
    DeleteCourseView,
    CreateEnrollmentView,
    UpdateEnrollmentStatusView
)

urlpatterns = [

    path(
        "enrollments/list/",
        EnrollmentListView.as_view(),
        name="enrollment_list"
    ),

    path(
        "enrollments/detail/<int:id>/",
        EnrollmentDetailView.as_view(),
        name="enrollment_detail"
    ),

    path(
        "enrollments/create/",
        CreateEnrollmentView.as_view(),
        name="enrollment_create"
    ),

    path(
        "enrollments/status/<int:id>/",
        UpdateEnrollmentStatusView.as_view(),
        name="enrollment_status"
    ),

    path(
        "courses/create/",
        CreateCourseView.as_view(),
        name="course_create"
    ),

    path(
        "course/list/",
        CourseListView.as_view(),
        name="course_list"
    ),

    path(
        "course/<int:id>/",
        CourseDetailView.as_view(),
        name="course_detail"
    ),

    path(
        "course/update/<int:id>/",
        UpdateCourseView.as_view(),
        name="course_update"
    ),

    path(
        "course/delete/<int:id>/",
        DeleteCourseView.as_view(),
        name="course_delete"
    )
]