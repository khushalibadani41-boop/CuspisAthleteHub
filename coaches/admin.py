
from django.contrib import admin
from .models import CoachProfile


@admin.register(CoachProfile)
class CoachProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'specialization',
        'experience_years',
        'availability',
        'hourly_rate',
    )

    list_filter = (
        'specialization',
        'availability',
    )

    search_fields = (
        'user__username',
        'user__email',
        'specialization',
    )
