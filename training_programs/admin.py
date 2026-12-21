
from django.contrib import admin
from .models import TrainingProgram, AthleteTrainingProgram


@admin.register(TrainingProgram)
class TrainingProgramAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'coach',
        'duration_weeks',
        'difficulty_level',
        'status',
        'start_date',
    )

    list_filter = (
        'difficulty_level',
        'status',
    )

    search_fields = (
        'title',
        'coach__username',
    )


@admin.register(AthleteTrainingProgram)
class AthleteTrainingProgramAdmin(admin.ModelAdmin):

    list_display = (
        'athlete',
        'program',
        'assigned_date',
        'is_completed',
    )

    list_filter = ('is_completed',)

    search_fields = (
        'athlete__username',
        'program__title',
    )
