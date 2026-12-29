
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Workout, Exercise
from .forms import WorkoutForm, ExerciseForm


# ==========================================
# 1. WORKOUT LIST
# ==========================================

@login_required
def workout_list(request):

    if request.user.role == 'COACH':
        workouts = Workout.objects.filter(
            coach=request.user
        ).select_related('training_program')

    elif request.user.role == 'ATHLETE':
        workouts = Workout.objects.filter(
            training_program__enrolled_athletes__athlete=request.user
        ).select_related('training_program').distinct()

    else:
        workouts = Workout.objects.all().select_related(
            'training_program', 'coach'
        )

    return render(
        request,
        'workouts/workout_list.html',
        {'workouts': workouts}
    )


# ==========================================
# 2. CREATE WORKOUT
# ==========================================

@login_required
def create_workout(request):

    if request.user.role != 'COACH':
        messages.error(request, "Only coaches can create workouts.")
        return redirect('workouts:workout_list')

    if request.method == 'POST':
        form = WorkoutForm(request.POST)

        if form.is_valid():
            workout = form.save(commit=False)
            workout.coach = request.user
            workout.save()

            messages.success(request, "Workout created successfully.")
            return redirect('workouts:workout_detail', pk=workout.pk)

    else:
        form = WorkoutForm()

    return render(
        request,
        'workouts/workout_form.html',
        {'form': form, 'page_title': 'Create Workout'}
    )


# ==========================================
# 3. WORKOUT DETAIL
# ==========================================

@login_required
def workout_detail(request, pk):

    workout = get_object_or_404(Workout, pk=pk)

    if request.user.role == 'COACH' and workout.coach != request.user:
        messages.error(request, "You cannot access this workout.")
        return redirect('workouts:workout_list')

    if request.user.role == 'ATHLETE':
        enrolled = workout.training_program.enrolled_athletes.filter(
            athlete=request.user
        ).exists()

        if not enrolled:
            messages.error(request, "You are not enrolled in this program.")
            return redirect('workouts:workout_list')

    exercises = workout.exercises.all()

    return render(
        request,
        'workouts/workout_detail.html',
        {
            'workout': workout,
            'exercises': exercises
        }
    )


# ==========================================
# 4. EDIT WORKOUT
# ==========================================

@login_required
def edit_workout(request, pk):

    workout = get_object_or_404(
        Workout,
        pk=pk,
        coach=request.user
    )

    if request.user.role != 'COACH':
        messages.error(request, "Only coaches can edit workouts.")
        return redirect('workouts:workout_list')

    if request.method == 'POST':
        form = WorkoutForm(request.POST, instance=workout)

        if form.is_valid():
            form.save()
            messages.success(request, "Workout updated successfully.")
            return redirect('workouts:workout_detail', pk=workout.pk)

    else:
        form = WorkoutForm(instance=workout)

    return render(
        request,
        'workouts/workout_form.html',
        {'form': form, 'page_title': 'Edit Workout'}
    )


# ==========================================
# 5. DELETE WORKOUT
# ==========================================

@login_required
@require_POST
def delete_workout(request, pk):

    workout = get_object_or_404(
        Workout,
        pk=pk,
        coach=request.user
    )

    if request.user.role != 'COACH':
        messages.error(request, "Only coaches can delete workouts.")
        return redirect('workouts:workout_list')

    workout.delete()

    messages.success(request, "Workout deleted successfully.")

    return redirect('workouts:workout_list')


# ==========================================
# 6. ADD EXERCISE
# ==========================================

@login_required
def add_exercise(request, workout_id):

    workout = get_object_or_404(
        Workout,
        pk=workout_id,
        coach=request.user
    )

    if request.user.role != 'COACH':
        messages.error(request, "Only coaches can add exercises.")
        return redirect('workouts:workout_list')

    if request.method == 'POST':
        form = ExerciseForm(request.POST)

        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.workout = workout
            exercise.save()

            messages.success(request, "Exercise added successfully.")
            return redirect('workouts:workout_detail', pk=workout.pk)

    else:
        form = ExerciseForm()

    return render(
        request,
        'workouts/exercise_form.html',
        {
            'form': form,
            'workout': workout,
            'page_title': 'Add Exercise'
        }
    )


# ==========================================
# 7. DELETE EXERCISE
# ==========================================

@login_required
@require_POST
def delete_exercise(request, pk):

    exercise = get_object_or_404(
        Exercise,
        pk=pk,
        workout__coach=request.user
    )

    workout_id = exercise.workout.id
    exercise.delete()

    messages.success(request, "Exercise deleted successfully.")

    return redirect('workouts:workout_detail', pk=workout_id)
