from django.contrib import admin
from .models import UserProfile, Workout, CalorieLog, WaterLog

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'height', 'weight', 'goal']

@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ['user', 'exercise_name', 'sets', 'reps', 'weight', 'date']
    list_filter = ['date', 'user']

@admin.register(CalorieLog)
class CalorieLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'calories', 'date']
    list_filter = ['date', 'user']

@admin.register(WaterLog)
class WaterLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'amount', 'date']
    list_filter = ['date', 'user']
