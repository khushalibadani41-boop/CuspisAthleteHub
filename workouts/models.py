
from django.db import models
from django.conf import settings
from training_programs.models import TrainingProgram


class Workout(models.Model):

    CATEGORY_CHOICES = [
        ('STRENGTH', 'Strength'),
        ('CARDIO', 'Cardio'),
        ('FLEXIBILITY', 'Flexibility'),
        ('YOGA', 'Yoga'),
        ('HIIT', 'HIIT'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    training_program = models.ForeignKey(
        TrainingProgram,
        on_delete=models.CASCADE,
        related_name='workouts'
    )

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    duration_minutes = models.PositiveIntegerField()

    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_workouts'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Exercise(models.Model):

    workout = models.ForeignKey(
        Workout,
        on_delete=models.CASCADE,
        related_name='exercises'
    )

    name = models.CharField(max_length=150)

    description = models.TextField(blank=True)

    sets = models.PositiveIntegerField(default=1)

    repetitions = models.PositiveIntegerField(default=1)

    rest_seconds = models.PositiveIntegerField(default=60)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
