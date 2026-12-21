
from django.contrib import admin
from .models import Workout, Exercise


class ExerciseInline(admin.TabularInline):
    model = Exercise
    extra = 1


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'training_program',
        'category',
        'duration_minutes',
        'coach',
    )

    list_filter = ('category',)

    search_fields = (
        'title',
        'coach__username',
        'training_program__title',
    )

    inlines = [ExerciseInline]


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'workout',
        'sets',
        'repetitions',
        'rest_seconds',
    )

    search_fields = ('name', 'workout__title')
