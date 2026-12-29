
from django.urls import path
from . import views

app_name = 'workouts'

urlpatterns = [

    path('', views.workout_list, name='workout_list'),

    path('create/', views.create_workout, name='create_workout'),

    path('<int:pk>/', views.workout_detail, name='workout_detail'),

    path('<int:pk>/edit/', views.edit_workout, name='edit_workout'),

    path('<int:pk>/delete/', views.delete_workout, name='delete_workout'),

    path('<int:workout_id>/add-exercise/', views.add_exercise, name='add_exercise'),

    path('exercise/<int:pk>/delete/', views.delete_exercise, name='delete_exercise'),

]
