# IronForge - Calorie Calculator Feature Update

## ✨ What's New

IronForge now includes an intelligent **Calorie Calculator** that provides personalized daily calorie recommendations based on your profile, activity level, and fitness goals!

---

## 🎯 Key Features Added

### 1. Smart Calorie Calculations
- **BMR (Basal Metabolic Rate)** - Calories burned at rest using Mifflin-St Jeor equation
- **TDEE (Total Daily Energy Expenditure)** - Total calories burned including activity
- **Goal-Based Recommendations** - Adjusted calories for weight loss, maintenance, or gain

### 2. Enhanced Profile Fields
New fields added to user profile:
- **Gender** (Male/Female) - Affects BMR calculation
- **Activity Level** - 5 options from sedentary to extra active
- **Fitness Goal** - Weight Loss, Maintain Weight, or Weight Gain (dropdown)

### 3. Beautiful Visual Display
On the Nutrition Tracker page:
- Gradient card showing all calorie metrics
- Real-time progress bar tracking today's intake
- Goal-specific nutrition tips and advice
- Warning prompt if profile is incomplete

---

## 📊 How It Works

### Step 1: Complete Your Profile
Navigate to Profile page and fill in:
- Age, Height, Weight
- Gender
- Activity Level
- Fitness Goal

### Step 2: View Recommendations
Go to Nutrition Tracker to see:
- Your BMR (base calories)
- Your TDEE (maintenance calories)
- Your recommended daily calories
- Today's calorie intake and progress

### Step 3: Track Progress
- Log your meals and calories
- Watch the progress bar fill up
- Get personalized nutrition tips
- Stay on track with your goals!

---

## 🔢 Example Scenarios

### Weight Loss Example
**Profile:** Male, 25 years, 175cm, 80kg, Moderately active
- BMR: 1,774 cal
- TDEE: 2,750 cal
- **Recommended: 2,250 cal/day** (500 cal deficit)
- Expected loss: 0.5kg per week

### Weight Gain Example
**Profile:** Female, 22 years, 165cm, 55kg, Very active
- BMR: 1,370 cal
- TDEE: 2,363 cal
- **Recommended: 2,863 cal/day** (500 cal surplus)
- Expected gain: 0.5kg per week

### Maintenance Example
**Profile:** Male, 30 years, 180cm, 75kg, Lightly active
- BMR: 1,731 cal
- TDEE: 2,380 cal
- **Recommended: 2,380 cal/day** (no change)
- Maintains current weight

---

## 🎨 Visual Changes

### Nutrition Tracker Page - Before
- Simple calorie and water logging forms
- Basic history tables

### Nutrition Tracker Page - After
- **New:** Large gradient card with 4 metrics (BMR, TDEE, Recommended, Today's Intake)
- **New:** Progress bar showing calorie goal completion
- **New:** Goal-specific nutrition tips
- **New:** Warning card if profile incomplete
- All previous features still available

### Profile Page - Before
- Age, Height, Weight, Goal (text field)

### Profile Page - After
- Age, Height, Weight (same)
- **New:** Gender dropdown
- **New:** Activity Level dropdown
- **New:** Fitness Goal dropdown (Weight Loss/Maintain/Gain)
- Better organized with 2-column grid layout

---

## 🔧 Technical Changes

### Database Changes
- Added `gender` field to UserProfile
- Added `activity_level` field to UserProfile
- Changed `goal` from text field to choice field
- Migration created and applied

### New Model Methods
```python
calculate_bmr()  # Returns Basal Metabolic Rate
calculate_tdee()  # Returns Total Daily Energy Expenditure
get_calorie_recommendation()  # Returns goal-adjusted calories
```

### Updated Views
- `calorie_water_tracker` now calculates and passes calorie data
- `profile_edit` updated to handle new fields

### Updated Templates
- `calorie_water.html` - Added recommendation card
- `profile_edit.html` - Added new form fields
- `dashboard.html` - Updated goal display

---

## 🎓 Educational Value

This feature teaches:
- **Nutrition Science** - BMR and TDEE calculations
- **Goal Setting** - Proper calorie deficits/surpluses
- **Health Awareness** - Understanding energy balance
- **Sustainable Fitness** - 0.5kg/week is safe and realistic

---

## 💡 Usage Tips

### For Weight Loss:
1. Set goal to "Weight Loss"
2. Eat at recommended calories (500 below TDEE)
3. Combine with regular exercise
4. Track consistently for best results

### For Weight Gain:
1. Set goal to "Weight Gain"
2. Eat at recommended calories (500 above TDEE)
3. Focus on protein-rich foods
4. Combine with strength training

### For Maintenance:
1. Set goal to "Maintain Weight"
2. Eat at TDEE
3. Perfect for body recomposition
4. Adjust if weight changes

---

## 🚀 Getting Started

1. **Run migrations** (already done):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

2. **Start the server**:
   ```bash
   python manage.py runserver
   ```

3. **Update your profile**:
   - Go to Profile page
   - Fill in all new fields
   - Save changes

4. **Check your recommendations**:
   - Go to Nutrition Tracker
   - See your personalized calorie plan
   - Start logging meals!

---

## 📱 Screenshots Guide

When making demo video or screenshots, show:

1. **Profile Page** - All new fields filled in
2. **Nutrition Tracker** - Full calorie recommendation card
3. **Progress Bar** - After logging some calories
4. **Different Goals** - Switch between loss/maintain/gain
5. **Warning Card** - What users see before completing profile

---

## ✅ Testing Completed

- [x] Database migrations successful
- [x] BMR calculation working (Mifflin-St Jeor equation)
- [x] TDEE calculation with activity multipliers
- [x] Goal-based recommendations (±500 calories)
- [x] Progress bar displays correctly
- [x] Warning card shows when profile incomplete
- [x] All form fields render properly
- [x] Dark mode compatibility maintained
- [x] Responsive design on mobile

---

## 🎯 Benefits

1. **Personalized** - Based on YOUR body and goals
2. **Scientific** - Uses proven formulas
3. **Motivating** - Visual progress tracking
4. **Educational** - Learn about BMR and TDEE
5. **Actionable** - Clear daily calorie target
6. **Flexible** - Easy to change goals
7. **Professional** - Portfolio-quality feature

---

## 📝 Documentation Created

1. **CALORIE_CALCULATOR_FEATURE.md** - Detailed technical documentation
2. **FEATURE_UPDATE_SUMMARY.md** - This file, user-friendly overview
3. Updated code comments in models.py

---

## 🎬 For Your Video

When explaining this feature in your 2-minute video:

**Show (10-15 seconds):**
1. Navigate to Profile page
2. Fill in gender, activity level, and goal
3. Save profile
4. Go to Nutrition Tracker
5. Point out the 4 calorie metrics
6. Log a meal
7. Show progress bar updating

**Say:**
"IronForge now includes an intelligent calorie calculator. After completing your profile with gender, activity level, and fitness goal, the app calculates your BMR, TDEE, and provides personalized daily calorie recommendations. Whether you want to lose weight, gain muscle, or maintain, IronForge tells you exactly how many calories to eat each day, with real-time progress tracking."

---

## 🏆 Project Impact

This feature elevates IronForge from a simple tracker to an **intelligent fitness companion** that:
- Provides scientific, personalized recommendations
- Educates users about nutrition
- Motivates with visual progress
- Demonstrates advanced full-stack skills
- Shows understanding of health/fitness domain

**Perfect for portfolio, interviews, and real-world use! 💪📊**
