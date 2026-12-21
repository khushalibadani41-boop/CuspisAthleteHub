
from django.db import models
from django.conf import settings


class TrainingProgram(models.Model):

    LEVEL_CHOICES = [
        ('BEGINNER', 'Beginner'),
        ('INTERMEDIATE', 'Intermediate'),
        ('ADVANCED', 'Advanced'),
    ]

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('INACTIVE', 'Inactive'),
        ('COMPLETED', 'Completed'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    coach = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_training_programs'
    )

    duration_weeks = models.PositiveIntegerField()

    difficulty_level = models.CharField(
        max_length=20,
        choices=LEVEL_CHOICES,
        default='BEGINNER'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    start_date = models.DateField(null=True, blank=True)

    end_date = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class AthleteTrainingProgram(models.Model):

    athlete = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assigned_training_programs'
    )

    program = models.ForeignKey(
        TrainingProgram,
        on_delete=models.CASCADE,
        related_name='enrolled_athletes'
    )

    assigned_date = models.DateField(auto_now_add=True)

    is_completed = models.BooleanField(default=False)

    notes = models.TextField(blank=True)

    class Meta:
        unique_together = ('athlete', 'program')

    def __str__(self):
        return f"{self.athlete.username} - {self.program.title}"
