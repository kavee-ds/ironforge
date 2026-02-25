from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile, Workout, CalorieLog, WaterLog

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['age', 'height', 'weight', 'gender', 'activity_level', 'goal']

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = Workout
        fields = ['exercise_name', 'sets', 'reps', 'weight', 'duration', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class CalorieLogForm(forms.ModelForm):
    class Meta:
        model = CalorieLog
        fields = ['calories', 'meal_description', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

class WaterLogForm(forms.ModelForm):
    class Meta:
        model = WaterLog
        fields = ['amount', 'date']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }
