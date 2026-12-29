
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('about/', views.about, name='about'),

    path('programs/', views.programs, name='programs'),

    path('fitness-classes/', views.fitness_classes,
         name='fitness_classes'),

    path('coaches/', views.coaches, name='coaches'),

    path('contact/', views.contact, name='contact'),
]
