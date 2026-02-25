from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Sum
from datetime import date, timedelta
from .models import UserProfile, Workout, CalorieLog, WaterLog
from .forms import SignUpForm, UserProfileForm, WorkoutForm, CalorieLogForm, WaterLogForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.create(user=user)
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'tracker/signup.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'tracker/login.html', {'form': form})

@login_required
def dashboard(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    today = date.today()
    
    # Today's stats
    today_calories = CalorieLog.objects.filter(user=request.user, date=today).aggregate(Sum('calories'))['calories__sum'] or 0
    today_water = WaterLog.objects.filter(user=request.user, date=today).aggregate(Sum('amount'))['amount__sum'] or 0
    today_workouts = Workout.objects.filter(user=request.user, date=today).count()
    
    # Weekly streak
    week_ago = today - timedelta(days=7)
    weekly_workouts = Workout.objects.filter(user=request.user, date__gte=week_ago).values('date').distinct().count()
    
    context = {
        'profile': profile,
        'today_calories': today_calories,
        'today_water': today_water,
        'today_workouts': today_workouts,
        'weekly_streak': weekly_workouts,
    }
    return render(request, 'tracker/dashboard.html', context)

@login_required
def workout_log(request):
    if request.method == 'POST':
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            return redirect('workout_log')
    else:
        form = WorkoutForm(initial={'date': date.today()})
    
    workouts = Workout.objects.filter(user=request.user)
    return render(request, 'tracker/workout_log.html', {'form': form, 'workouts': workouts})

@login_required
def calorie_water_tracker(request):
    calorie_form = CalorieLogForm(initial={'date': date.today()})
    water_form = WaterLogForm(initial={'date': date.today()})
    
    if request.method == 'POST':
        if 'calorie_submit' in request.POST:
            calorie_form = CalorieLogForm(request.POST)
            if calorie_form.is_valid():
                calorie_log = calorie_form.save(commit=False)
                calorie_log.user = request.user
                calorie_log.save()
                return redirect('calorie_water_tracker')
        elif 'water_submit' in request.POST:
            water_form = WaterLogForm(request.POST)
            if water_form.is_valid():
                water_log = water_form.save(commit=False)
                water_log.user = request.user
                water_log.save()
                return redirect('calorie_water_tracker')
    
    # Get user profile for calorie recommendations
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    # Calculate calorie recommendations
    bmr = profile.calculate_bmr()
    tdee = profile.calculate_tdee()
    recommended_calories = profile.get_calorie_recommendation()
    
    today = date.today()
    today_calories = CalorieLog.objects.filter(user=request.user, date=today).aggregate(Sum('calories'))['calories__sum'] or 0
    today_water = WaterLog.objects.filter(user=request.user, date=today).aggregate(Sum('amount'))['amount__sum'] or 0
    water_goal = 3.0  # 3 liters goal
    water_percentage = min((today_water / water_goal) * 100, 100)
    
    # Calculate calorie progress
    calorie_percentage = 0
    if recommended_calories:
        calorie_percentage = min((today_calories / recommended_calories) * 100, 100)
    
    calorie_logs = CalorieLog.objects.filter(user=request.user)
    water_logs = WaterLog.objects.filter(user=request.user)
    
    context = {
        'calorie_form': calorie_form,
        'water_form': water_form,
        'calorie_logs': calorie_logs,
        'water_logs': water_logs,
        'today_water': today_water,
        'water_percentage': water_percentage,
        'today_calories': today_calories,
        'bmr': bmr,
        'tdee': tdee,
        'recommended_calories': recommended_calories,
        'calorie_percentage': calorie_percentage,
        'profile': profile,
    }
    return render(request, 'tracker/calorie_water.html', context)

@login_required
def profile_edit(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = UserProfileForm(instance=profile)
    
    bmi = None
    if profile.height and profile.weight:
        height_m = profile.height / 100
        bmi = round(profile.weight / (height_m ** 2), 2)
    
    return render(request, 'tracker/profile_edit.html', {'form': form, 'bmi': bmi})
