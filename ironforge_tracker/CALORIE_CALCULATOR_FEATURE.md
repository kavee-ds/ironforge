# Calorie Calculator Feature Documentation

## 🎯 Overview

IronForge now includes an intelligent calorie calculator that provides personalized daily calorie recommendations based on your profile, activity level, and fitness goals.

---

## 🔬 How It Works

### 1. BMR (Basal Metabolic Rate)
The calculator uses the **Mifflin-St Jeor Equation** to calculate your BMR - the number of calories your body burns at rest.

**For Males:**
```
BMR = 10 × weight(kg) + 6.25 × height(cm) - 5 × age + 5
```

**For Females:**
```
BMR = 10 × weight(kg) + 6.25 × height(cm) - 5 × age - 161
```

### 2. TDEE (Total Daily Energy Expenditure)
Your BMR is multiplied by an activity factor to get your TDEE - the total calories you burn in a day.

**Activity Multipliers:**
- Sedentary (little or no exercise): BMR × 1.2
- Lightly active (exercise 1-3 days/week): BMR × 1.375
- Moderately active (exercise 3-5 days/week): BMR × 1.55
- Very active (exercise 6-7 days/week): BMR × 1.725
- Extra active (very intense exercise daily): BMR × 1.9

### 3. Goal-Based Recommendations
Based on your fitness goal, the calculator adjusts your TDEE:

- **Weight Loss**: TDEE - 500 calories (0.5kg loss per week)
- **Maintain Weight**: TDEE (no change)
- **Weight Gain**: TDEE + 500 calories (0.5kg gain per week)

---

## 📋 Required Profile Information

To get calorie recommendations, users must complete:

1. **Age** - Required for BMR calculation
2. **Height (cm)** - Required for BMR calculation
3. **Weight (kg)** - Required for BMR calculation
4. **Gender** - Male or Female (affects BMR formula)
5. **Activity Level** - Choose from 5 activity levels
6. **Fitness Goal** - Weight Loss, Maintain, or Weight Gain

---

## 🎨 User Interface

### Nutrition Tracker Page

**When Profile is Complete:**
Shows a beautiful gradient card with:
- BMR value
- TDEE (maintenance calories)
- Recommended daily calories
- Today's calorie intake
- Progress bar showing percentage of goal
- Goal-specific nutrition tips

**When Profile is Incomplete:**
Shows a warning card prompting users to complete their profile with a direct link to the profile page.

---

## 💡 Example Calculations

### Example 1: Weight Loss
**Profile:**
- Gender: Male
- Age: 25 years
- Height: 175 cm
- Weight: 80 kg
- Activity: Moderately active
- Goal: Weight Loss

**Calculations:**
1. BMR = 10(80) + 6.25(175) - 5(25) + 5 = 1,774 calories
2. TDEE = 1,774 × 1.55 = 2,750 calories
3. Recommended = 2,750 - 500 = **2,250 calories/day**

**Result:** Eating 2,250 calories daily will create a 500 calorie deficit for healthy weight loss.

### Example 2: Weight Gain
**Profile:**
- Gender: Female
- Age: 22 years
- Height: 165 cm
- Weight: 55 kg
- Activity: Very active
- Goal: Weight Gain

**Calculations:**
1. BMR = 10(55) + 6.25(165) - 5(22) - 161 = 1,370 calories
2. TDEE = 1,370 × 1.725 = 2,363 calories
3. Recommended = 2,363 + 500 = **2,863 calories/day**

**Result:** Eating 2,863 calories daily will create a 500 calorie surplus for muscle gain.

---

## 🎯 Nutrition Tips Provided

### For Weight Loss:
"You're in a 500 calorie deficit for healthy weight loss (0.5kg per week). Stay consistent and combine with exercise!"

### For Weight Gain:
"You're in a 500 calorie surplus for muscle gain (0.5kg per week). Focus on protein-rich foods and strength training!"

### For Maintenance:
"You're eating at maintenance to keep your current weight. Perfect for body recomposition!"

---

## 📊 Visual Features

1. **Four-Card Display:**
   - BMR with "Calories at rest" label
   - TDEE with "With activity level" label
   - Recommended calories with goal-specific label
   - Today's intake with percentage

2. **Progress Bar:**
   - Shows today's calorie intake vs. recommended
   - Visual percentage display
   - Color-coded (white on gradient background)

3. **Nutrition Tip Card:**
   - Goal-specific advice
   - Motivational messaging
   - Actionable recommendations

---

## 🔧 Technical Implementation

### Models (tracker/models.py)
Added to UserProfile:
- `gender` - CharField with choices (M/F)
- `activity_level` - CharField with 5 activity choices
- `goal` - CharField with 3 goal choices (lose/maintain/gain)

Added methods:
- `calculate_bmr()` - Returns BMR using Mifflin-St Jeor
- `calculate_tdee()` - Returns TDEE with activity multiplier
- `get_calorie_recommendation()` - Returns goal-adjusted calories

### Views (tracker/views.py)
Updated `calorie_water_tracker` view to:
- Get user profile
- Calculate BMR, TDEE, and recommendations
- Calculate today's calorie intake
- Calculate progress percentage
- Pass all data to template

### Templates
Updated `calorie_water.html` to:
- Display calorie recommendation card when profile complete
- Show warning card when profile incomplete
- Display progress bar and nutrition tips
- Provide link to profile completion

---

## 🎓 Educational Value

This feature demonstrates:
- Scientific calorie calculation methods
- Conditional logic based on user data
- Model methods for business logic
- Complex template rendering
- User experience design (progressive disclosure)
- Health and fitness domain knowledge

---

## 🚀 Future Enhancements

Potential improvements:
1. **Macronutrient Breakdown** - Calculate protein/carbs/fat ratios
2. **Weekly Calorie Cycling** - Different calories on workout vs. rest days
3. **Progress Tracking** - Show weight change over time vs. calorie intake
4. **Meal Suggestions** - Recommend meals to hit calorie targets
5. **Calorie Burn from Workouts** - Add exercise calories to TDEE
6. **Custom Goals** - Allow users to set custom calorie targets
7. **Notifications** - Alert when approaching daily calorie limit

---

## 📱 Mobile Responsiveness

The calorie recommendation card is fully responsive:
- 4 columns on desktop (md:grid-cols-4)
- 1 column on mobile (grid-cols-1)
- Maintains readability on all screen sizes
- Touch-friendly buttons and links

---

## ✅ Testing Checklist

To test the feature:
1. [ ] Create new user account
2. [ ] Navigate to Nutrition Tracker - see warning card
3. [ ] Click "Complete Profile Now"
4. [ ] Fill in all profile fields (age, height, weight, gender, activity, goal)
5. [ ] Save profile
6. [ ] Return to Nutrition Tracker
7. [ ] Verify BMR, TDEE, and recommended calories display
8. [ ] Log some calories
9. [ ] Verify progress bar updates
10. [ ] Check nutrition tip matches selected goal
11. [ ] Test with different goals (lose/maintain/gain)
12. [ ] Test with different activity levels
13. [ ] Test with male and female profiles

---

## 🎯 Key Benefits

1. **Personalized** - Calculations based on individual profile
2. **Scientific** - Uses proven Mifflin-St Jeor equation
3. **Goal-Oriented** - Adjusts for weight loss/gain/maintenance
4. **Educational** - Shows BMR and TDEE separately
5. **Motivational** - Progress tracking and tips
6. **User-Friendly** - Clear visual presentation
7. **Actionable** - Provides specific daily calorie target

---

## 📚 References

- Mifflin-St Jeor Equation: Mifflin MD, St Jeor ST, Hill LA, et al. "A new predictive equation for resting energy expenditure in healthy individuals." Am J Clin Nutr. 1990;51(2):241-247.
- Activity multipliers based on standard fitness industry calculations
- 500 calorie deficit/surplus for 0.5kg/week change is a safe, sustainable rate

---

**This feature transforms IronForge from a simple tracker into an intelligent fitness companion! 💪📊**
