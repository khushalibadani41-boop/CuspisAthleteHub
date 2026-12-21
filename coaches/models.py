
from django.db import models
from django.conf import settings


class CoachProfile(models.Model):

    SPECIALIZATION_CHOICES = [
        ('STRENGTH', 'Strength Training'),
        ('CARDIO', 'Cardio Training'),
        ('YOGA', 'Yoga'),
        ('FITNESS', 'General Fitness'),
        ('NUTRITION', 'Nutrition'),
        ('SPORTS', 'Sports Training'),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='coach_profile'
    )

    specialization = models.CharField(
        max_length=30,
        choices=SPECIALIZATION_CHOICES
    )

    experience_years = models.PositiveIntegerField(default=0)

    certifications = models.TextField(blank=True)

    bio = models.TextField(blank=True)

    availability = models.BooleanField(default=True)

    hourly_rate = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Coach"
