
from django.contrib import admin
from .models import AthleteProgress


@admin.register(AthleteProgress)
class AthleteProgressAdmin(admin.ModelAdmin):
    list_display = (
        'athlete',
        'recorded_date',
        'weight',
        'body_fat_percentage',
    )
    list_filter = ('recorded_date',)
    search_fields = ('athlete__username', 'achievements')
    ordering = ('-recorded_date',)
