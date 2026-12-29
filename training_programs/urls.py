
from django.urls import path
from . import views

app_name = 'training_programs'

urlpatterns = [
    path(
        '',
        views.program_list,
        name='program_list'
    ),

    path(
        '<int:pk>/',
        views.program_detail,
        name='program_detail'
    ),

    path(
        '<int:pk>/enroll/',
        views.enroll_program,
        name='enroll_program'
    ),

    path(
        'my-enrollments/',
        views.my_enrollments,
        name='my_enrollments'
    ),

    path(
    'coach-enrollments/',
    views.coach_enrollments,
    name='coach_enrollments'
),

path(
    'update-progress/<int:enrollment_id>/',
    views.update_progress,
    name='update_progress'
),
]
