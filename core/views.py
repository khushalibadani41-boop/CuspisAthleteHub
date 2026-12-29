
from django.shortcuts import render
from django.contrib.auth import get_user_model

from training_programs.models import TrainingProgram


User = get_user_model()


# =====================================
# 1. HOME PAGE
# =====================================

def home(request):
    programs = TrainingProgram.objects.filter(
        status='ACTIVE'
    ).order_by('-created_at')[:3]

    coaches = User.objects.filter(
        role='COACH',
        is_active=True
    )[:3]

    context = {
        'programs': programs,
        'coaches': coaches,
    }

    return render(request, 'core/home.html', context)


# =====================================
# 2. ABOUT PAGE
# =====================================

def about(request):
    return render(request, 'core/about.html')


# =====================================
# 3. TRAINING PROGRAMS PAGE
# =====================================

def programs(request):
    all_programs = TrainingProgram.objects.filter(
        status='ACTIVE'
    ).order_by('-created_at')

    context = {
        'programs': all_programs,
    }

    return render(request, 'core/programs.html', context)


# =====================================
# 4. FITNESS CLASSES PAGE
# =====================================

def fitness_classes(request):
    return render(request, 'core/fitness_classes.html')


# =====================================
# 5. COACHES PAGE
# =====================================

def coaches(request):
    all_coaches = User.objects.filter(
        role='COACH',
        is_active=True
    ).order_by('username')

    context = {
        'coaches': all_coaches,
    }

    return render(request, 'core/coaches.html', context)


# =====================================
# 6. CONTACT PAGE
# =====================================

def contact(request):
    return render(request, 'core/contact.html')
