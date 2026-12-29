
from django import forms
from .models import Workout, Exercise


class WorkoutForm(forms.ModelForm):

    class Meta:
        model = Workout

        fields = [
            'title',
            'description',
            'training_program',
            'category',
            'duration_minutes',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter workout title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter workout description'
            }),

            'training_program': forms.Select(attrs={
                'class': 'form-control'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'duration_minutes': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
        }


class ExerciseForm(forms.ModelForm):

    class Meta:
        model = Exercise

        fields = [
            'name',
            'description',
            'sets',
            'repetitions',
            'rest_seconds',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3
            }),

            'sets': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'repetitions': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'rest_seconds': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 0
            }),
        }
