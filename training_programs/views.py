
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import TrainingProgram, AthleteTrainingProgram


# =====================================
# 1. TRAINING PROGRAM LIST
# =====================================

def program_list(request):

    programs = TrainingProgram.objects.filter(
        status='ACTIVE'
    ).select_related('coach')

    context = {
        'programs': programs
    }

    return render(
        request,
        'training_programs/program_list.html',
        context
    )


# =====================================
# 2. TRAINING PROGRAM DETAIL
# =====================================

def program_detail(request, pk):

    program = get_object_or_404(
        TrainingProgram,
        pk=pk,
        status='ACTIVE'
    )

    is_enrolled = False

    if request.user.is_authenticated:
        is_enrolled = AthleteTrainingProgram.objects.filter(
            athlete=request.user,
            program=program
        ).exists()

    context = {
        'program': program,
        'is_enrolled': is_enrolled
    }

    return render(
        request,
        'training_programs/program_detail.html',
        context
    )


# =====================================
# 3. ENROLL IN TRAINING PROGRAM
# =====================================

@login_required
def enroll_program(request, pk):

    if request.method != 'POST':
        return redirect(
            'training_programs:program_detail',
            pk=pk
        )

    program = get_object_or_404(
        TrainingProgram,
        pk=pk,
        status='ACTIVE'
    )

    # Prevent coach from enrolling in own program
    if program.coach_id == request.user.id:
        messages.error(
            request,
            "You cannot enroll in your own program."
        )
        return redirect(
            'training_programs:program_detail',
            pk=pk
        )

    enrollment, created = AthleteTrainingProgram.objects.get_or_create(
        athlete=request.user,
        program=program
    )

    if created:
        messages.success(
            request,
            "Congratulations! You have successfully enrolled."
        )
    else:
        messages.info(
            request,
            "You are already enrolled in this program."
        )

    return redirect(
        'training_programs:program_detail',
        pk=pk
    )


# =====================================
# 4. MY ENROLLMENTS
# =====================================

@login_required
def my_enrollments(request):

    enrollments = AthleteTrainingProgram.objects.filter(
        athlete=request.user
    ).select_related(
        'program',
        'program__coach'
    ).order_by('-assigned_date')

    context = {
        'enrollments': enrollments
    }

    return render(
        request,
        'training_programs/my_enrollments.html',
        context
    )
# =====================================
# 5. COACH UPDATE ATHLETE PROGRESS
# =====================================

@login_required
def update_progress(request, enrollment_id):

    if request.method != 'POST':
        return redirect('training_programs:program_list')

    # Only Coach can update progress
    if request.user.role != 'COACH':
        messages.error(
            request,
            "Only coaches can update athlete progress."
        )
        return redirect('training_programs:program_list')

    enrollment = get_object_or_404(
        AthleteTrainingProgram,
        id=enrollment_id,
        program__coach=request.user
    )

    enrollment.is_completed = not enrollment.is_completed
    enrollment.save()

    if enrollment.is_completed:
        messages.success(
            request,
            "Athlete program marked as completed."
        )
    else:
        messages.info(
            request,
            "Athlete program marked as in progress."
        )

    return redirect('training_programs:coach_enrollments')
# =====================================
# 6. COACH ENROLLED ATHLETES
# =====================================

@login_required
def coach_enrollments(request):

    if request.user.role != 'COACH':
        messages.error(
            request,
            "Only coaches can access this page."
        )
        return redirect('training_programs:program_list')

    enrollments = AthleteTrainingProgram.objects.filter(
        program__coach=request.user
    ).select_related(
        'athlete',
        'program'
    ).order_by('-assigned_date')

    context = {
        'enrollments': enrollments
    }

    return render(
        request,
        'training_programs/coach_enrollments.html',
        context
    )