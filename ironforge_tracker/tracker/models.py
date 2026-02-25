from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    
    ACTIVITY_CHOICES = [
        ('sedentary', 'Sedentary (little or no exercise)'),
        ('light', 'Lightly active (exercise 1-3 days/week)'),
        ('moderate', 'Moderately active (exercise 3-5 days/week)'),
        ('very', 'Very active (exercise 6-7 days/week)'),
        ('extra', 'Extra active (very intense exercise daily)'),
    ]
    
    GOAL_CHOICES = [
        ('lose', 'Weight Loss'),
        ('maintain', 'Maintain Weight'),
        ('gain', 'Weight Gain'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField(null=True, blank=True)
    height = models.FloatField(null=True, blank=True, help_text="Height in cm")
    weight = models.FloatField(null=True, blank=True, help_text="Weight in kg")
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, null=True, blank=True)
    activity_level = models.CharField(max_length=20, choices=ACTIVITY_CHOICES, null=True, blank=True)
    goal = models.CharField(max_length=20, choices=GOAL_CHOICES, null=True, blank=True)
    
    def calculate_bmr(self):
        """Calculate Basal Metabolic Rate using Mifflin-St Jeor Equation"""
        if not all([self.weight, self.height, self.age, self.gender]):
            return None
        
        if self.gender == 'M':
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age + 5
        else:
            bmr = 10 * self.weight + 6.25 * self.height - 5 * self.age - 161
        
        return round(bmr, 2)
    
    def calculate_tdee(self):
        """Calculate Total Daily Energy Expenditure"""
        bmr = self.calculate_bmr()
        if not bmr or not self.activity_level:
            return None
        
        activity_multipliers = {
            'sedentary': 1.2,
            'light': 1.375,
            'moderate': 1.55,
            'very': 1.725,
            'extra': 1.9,
        }
        
        tdee = bmr * activity_multipliers.get(self.activity_level, 1.2)
        return round(tdee, 2)
    
    def get_calorie_recommendation(self):
        """Get calorie recommendation based on goal"""
        tdee = self.calculate_tdee()
        if not tdee or not self.goal:
            return None
        
        recommendations = {
            'lose': tdee - 500,  # 500 calorie deficit for weight loss
            'maintain': tdee,
            'gain': tdee + 500,  # 500 calorie surplus for weight gain
        }
        
        return round(recommendations.get(self.goal, tdee), 2)
    
    def __str__(self):
        return f"{self.user.username}'s Profile"

class Workout(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    exercise_name = models.CharField(max_length=200)
    sets = models.IntegerField()
    reps = models.IntegerField()
    weight = models.FloatField(help_text="Weight in kg")
    duration = models.IntegerField(help_text="Duration in minutes", null=True, blank=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.exercise_name} on {self.date}"

class CalorieLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    calories = models.IntegerField()
    meal_description = models.TextField(blank=True)
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.calories} cal on {self.date}"

class WaterLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    amount = models.FloatField(help_text="Amount in liters")
    date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-date', '-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.amount}L on {self.date}"
