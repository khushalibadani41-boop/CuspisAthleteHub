
from django.contrib import admin
from .models import TrainingSession


@admin.register(TrainingSession)
class TrainingSessionAdmin(admin.ModelAdmin):
    list_display = (
        'athlete',
        'coach',
        'training_program',
        'session_date',
        'start_time',
        'end_time',
        'status',
    )
    list_filter = ('status', 'session_date')
    search_fields = (
        'athlete__username',
        'coach__username',
        'training_program__title',
    )
