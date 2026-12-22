from django.urls import path

from .views import (
    EnrollmentListView,
    EnrollmentDetailView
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
    )
]