# IronForge - Complete Project Documentation

## 📋 Project Overview

IronForge is a professional Django-based fitness tracking web application designed for gym enthusiasts to monitor their workouts, nutrition, and overall fitness progress. The application provides a clean, modern interface with dark/light mode support and comprehensive tracking features.

---

## 🎯 Core Features

### 1. Authentication System
- **Signup Page**: New users can create accounts with username, email, and password
- **Login Page**: Secure authentication using Django's built-in auth system
- **Session Management**: Users remain logged in across sessions
- **Logout**: Secure logout functionality with redirect to login page

### 2. Dashboard (Home Page)
The central hub displaying:
- **Profile Summary Card**: Shows user's age, height, weight, and fitness goal in a gradient card
- **Today's Statistics**:
  - Total calories consumed today
  - Total water intake today (in liters)
  - Number of workouts completed today
  - Weekly workout streak (days with workouts in the last 7 days)
- **Quick Action Buttons**: Fast access to add workouts, log calories, and log water

### 3. Workout Log Page
Complete workout tracking system:
- **Add Workout Form**: Log exercises with:
  - Exercise name (e.g., "Bench Press", "Squats")
  - Number of sets
  - Number of reps per set
  - Weight lifted (in kg)
  - Duration (in minutes, optional)
  - Date of workout
- **Workout History Table**: Displays all previous workouts in a sortable table format
- **Data Persistence**: All workouts are saved to the database and linked to the user

### 4. Nutrition Tracker Page
Dual tracking for calories and water:
- **Calorie Logging**:
  - Input calorie amount
  - Add meal description (optional)
  - Select date
  - View complete calorie history in a table
- **Water Logging**:
  - Input water amount in liters
  - Select date
  - Visual progress bar showing daily water goal (3L target)
  - Percentage completion display
  - View complete water intake history
- **Daily Summaries**: Automatically calculates totals for the current day

### 5. Profile Management Page
User profile customization and health metrics:
- **Editable Profile Fields**:
  - Age
  - Height (in centimeters)
  - Weight (in kilograms)
  - Fitness goal (text description)
- **BMI Calculator**:
  - Automatically calculates BMI when height and weight are provided
  - Formula: BMI = weight(kg) / (height(m))²
  - Color-coded health categories:
    - Underweight: BMI < 18.5 (Blue)
    - Normal: BMI 18.5-24.9 (Green)
    - Overweight: BMI 25-29.9 (Yellow)
    - Obese: BMI ≥ 30 (Red)
  - Health recommendations for each category

### 6. Dark/Light Mode
- **Theme Toggle**: Button in navigation bar to switch between themes
- **Persistent Preference**: Theme choice saved in browser's localStorage
- **Automatic Application**: Theme applies across all pages instantly
- **Smooth Transitions**: CSS transitions for seamless theme switching

---

## 🏗️ Technical Architecture

### Backend Structure

#### Models (tracker/models.py)
Four main database models:

1. **UserProfile**
   - One-to-one relationship with Django's User model
   - Fields: age, height, weight, goal
   - Automatically created when user signs up

2. **Workout**
   - Foreign key to User (many workouts per user)
   - Fields: exercise_name, sets, reps, weight, duration, date, created_at
   - Ordered by date (newest first)

3. **CalorieLog**
   - Foreign key to User
   - Fields: calories, meal_description, date, created_at
   - Tracks daily calorie intake

4. **WaterLog**
   - Foreign key to User
   - Fields: amount (in liters), date, created_at
   - Tracks daily water consumption

#### Views (tracker/views.py)
Seven main view functions:

1. **signup(request)**
   - Handles user registration
   - Creates UserProfile automatically
   - Logs user in after successful signup
   - Redirects to dashboard

2. **user_login(request)**
   - Authenticates existing users
   - Validates credentials
   - Redirects to dashboard on success

3. **dashboard(request)**
   - Requires login (@login_required decorator)
   - Calculates today's statistics using database aggregation
   - Computes weekly workout streak
   - Passes context data to template

4. **workout_log(request)**
   - Handles GET (display form) and POST (save workout)
   - Associates workout with logged-in user
   - Retrieves and displays all user's workouts
   - Pre-fills date with today's date

5. **calorie_water_tracker(request)**
   - Dual form handling (calorie_submit and water_submit)
   - Calculates today's water total
   - Computes water progress percentage (max 100%)
   - Displays history for both calories and water

6. **profile_edit(request)**
   - Updates user profile information
   - Calculates BMI if height and weight exist
   - Saves changes to database
   - Redirects to dashboard after save

7. **Django's LogoutView**
   - Built-in view for secure logout
   - Configured in urls.py

#### Forms (tracker/forms.py)
Five form classes for data validation:

1. **SignUpForm**: Extends UserCreationForm with email field
2. **UserProfileForm**: For editing profile data
3. **WorkoutForm**: For logging workouts with date picker
4. **CalorieLogForm**: For logging calories with date picker
5. **WaterLogForm**: For logging water intake with date picker

#### URLs (tracker/urls.py)
Route mapping:
- `/` → Dashboard
- `/signup/` → Signup page
- `/login/` → Login page
- `/logout/` → Logout action
- `/workout/` → Workout log page
- `/calorie-water/` → Nutrition tracker
- `/profile/` → Profile edit page

#### Admin Panel (tracker/admin.py)
Registered all models with custom admin displays:
- List views with relevant fields
- Filtering by date and user
- Easy data management for administrators

### Frontend Structure

#### Base Template (templates/base.html)
Master template with:
- Tailwind CSS CDN integration
- Dark mode configuration
- Navigation bar (shown only when logged in):
  - Logo and app name
  - Links to all main pages
  - Dark/light mode toggle button
  - Username display
  - Logout button
- JavaScript for dark mode toggle with localStorage persistence
- Gym-themed background pattern (SVG dumbbell pattern)

#### Page Templates
All templates extend base.html:

1. **login.html**
   - Centered card layout
   - Gym-themed design with emoji
   - Form with username and password fields
   - Error message display
   - Link to signup page
   - Custom CSS for input styling

2. **signup.html**
   - Similar design to login
   - Additional fields: email, password confirmation
   - Field-level error messages
   - Link to login page

3. **dashboard.html**
   - Grid layout for statistics cards
   - Gradient profile summary card
   - Four stat cards with emojis and colors:
     - Calories (orange, fire emoji)
     - Water (blue, water drop emoji)
     - Workouts (green, weightlifter emoji)
     - Streak (purple, fire emoji)
   - Quick action buttons in 3-column grid

4. **workout_log.html**
   - Two-section layout
   - Top: Add workout form (3-column grid on desktop)
   - Bottom: Workout history table
   - Responsive table with hover effects
   - Empty state message when no workouts

5. **calorie_water.html**
   - Two-column layout for forms
   - Left: Calorie logging form with textarea
   - Right: Water logging form with progress bar
   - Visual water progress indicator
   - Two separate history tables below
   - Form submission with named buttons

6. **profile_edit.html**
   - Two-column layout
   - Left: Profile edit form
   - Right: BMI calculator display
   - Dynamic BMI calculation
   - Color-coded health categories
   - BMI reference guide
   - Empty state when no height/weight

### Database (SQLite)
- **db.sqlite3**: Local database file
- Tables created by Django migrations:
  - auth_user (Django's user table)
  - tracker_userprofile
  - tracker_workout
  - tracker_calorielog
  - tracker_waterlog
  - Plus Django's default tables (sessions, admin, etc.)

### Static Files
- **Tailwind CSS**: Loaded via CDN (no local files needed)
- **Custom CSS**: Inline in templates for form styling and dark mode
- **JavaScript**: Inline for dark mode toggle functionality

---

## 🔧 Configuration Files

### settings.py (ironforge/settings.py)
Key configurations:
- **INSTALLED_APPS**: Added 'tracker' app
- **TEMPLATES**: Set DIRS to include 'templates' folder
- **STATIC_URL & STATICFILES_DIRS**: Configured for static files
- **LOGIN_URL**: Set to 'login' for @login_required decorator
- **LOGIN_REDIRECT_URL**: Redirects to 'dashboard' after login
- **LOGOUT_REDIRECT_URL**: Redirects to 'login' after logout
- **DATABASE**: SQLite configuration (default)

### requirements.txt
Dependencies:
- Django>=4.2,<5.0 (web framework)
- pillow>=10.0.0 (image handling, required by Django)

### .gitignore
Excludes from version control:
- Python cache files (__pycache__, *.pyc)
- Virtual environment folders
- Database file (db.sqlite3)
- Media and static files
- IDE configuration files
- OS-specific files

---

## 📊 Data Flow Examples

### Example 1: Logging a Workout
1. User clicks "Add Workout" on dashboard
2. Navigates to `/workout/` page
3. Fills form: "Bench Press", 3 sets, 10 reps, 60kg, 30 min, today's date
4. Submits form (POST request)
5. View validates form data
6. Creates Workout object linked to user
7. Saves to database
8. Redirects back to workout log page
9. New workout appears in history table

### Example 2: Viewing Dashboard Stats
1. User logs in and lands on dashboard
2. View queries database:
   - `CalorieLog.objects.filter(user=request.user, date=today).aggregate(Sum('calories'))`
   - `WaterLog.objects.filter(user=request.user, date=today).aggregate(Sum('amount'))`
   - `Workout.objects.filter(user=request.user, date=today).count()`
   - `Workout.objects.filter(user=request.user, date__gte=week_ago).values('date').distinct().count()`
3. Passes calculated values to template
4. Template displays stats in cards

### Example 3: BMI Calculation
1. User navigates to profile page
2. Enters height: 175 cm, weight: 70 kg
3. Submits form
4. View saves data to UserProfile
5. Calculates: height_m = 175/100 = 1.75
6. BMI = 70 / (1.75²) = 22.86
7. Rounds to 2 decimals: 22.86
8. Template checks: 18.5 ≤ 22.86 < 25 → "Normal Weight"
9. Displays green card with encouragement message

---

## 🎨 Design Features

### Color Scheme
- **Primary**: Indigo (#4F46E5) - Navigation, buttons, branding
- **Accent Colors**:
  - Orange (#F97316) - Calories
  - Blue (#3B82F6) - Water
  - Green (#10B981) - Workouts
  - Purple (#A855F7) - Streaks
- **Dark Mode**: Gray scale (#1F2937, #374151, #4B5563)
- **Light Mode**: White and light grays

### UI/UX Elements
- **Rounded Corners**: All cards use rounded-xl (1rem radius)
- **Shadows**: shadow-lg for depth
- **Hover Effects**: Color transitions on buttons and table rows
- **Responsive Grid**: Adapts from 1 column (mobile) to 2-4 columns (desktop)
- **Emojis**: Visual indicators (💪, 🔥, 💧, 🏋️, 🍎, 👤)
- **Progress Bars**: Visual feedback for water intake
- **Gradient Cards**: Eye-catching profile summary

### Accessibility
- **Semantic HTML**: Proper use of nav, main, form elements
- **Labels**: All form inputs have associated labels
- **Color Contrast**: Sufficient contrast in both themes
- **Responsive Design**: Works on all screen sizes
- **Keyboard Navigation**: All interactive elements accessible via keyboard

---

## 🚀 Setup and Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Migrations** (Already done, but for reference)
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser** (For admin access)
   ```bash
   python manage.py createsuperuser
   ```
   - Enter username, email, and password
   - Use this to access `/admin/` panel

4. **Run Development Server**
   ```bash
   python manage.py runserver
   ```

5. **Access Application**
   - Main app: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### First-Time Usage
1. Navigate to http://127.0.0.1:8000/
2. Click "Sign up" to create an account
3. Fill in username, email, and passwords
4. Automatically logged in and redirected to dashboard
5. Click "Profile" to add age, height, weight, and goal
6. Start logging workouts and nutrition!

---

## 📱 Page-by-Page Functionality

### Login Page (`/login/`)
- **Purpose**: Authenticate existing users
- **Fields**: Username, Password
- **Validation**: Shows error if credentials are invalid
- **Success**: Redirects to dashboard
- **Link**: "Sign up" link for new users

### Signup Page (`/signup/`)
- **Purpose**: Register new users
- **Fields**: Username, Email, Password, Confirm Password
- **Validation**: 
  - Username must be unique
  - Password must meet Django's requirements (8+ chars, not all numeric)
  - Passwords must match
- **Success**: Auto-login and redirect to dashboard
- **Link**: "Login" link for existing users

### Dashboard (`/`)
- **Purpose**: Overview of fitness progress
- **Sections**:
  1. Profile card (gradient background)
  2. Today's stats (4 cards)
  3. Quick actions (3 buttons)
- **Data**: Real-time calculations from database
- **Navigation**: Links to all other pages in navbar

### Workout Log (`/workout/`)
- **Purpose**: Track exercise sessions
- **Top Section**: Add new workout form
  - All fields required except duration
  - Date defaults to today
  - Submit button adds to database
- **Bottom Section**: History table
  - Shows all workouts, newest first
  - Columns: Date, Exercise, Sets, Reps, Weight, Duration
  - Hover effect on rows
  - Empty state message if no data

### Nutrition Tracker (`/calorie-water/`)
- **Purpose**: Monitor daily nutrition
- **Left Panel**: Calorie logging
  - Calories (number)
  - Meal description (optional text)
  - Date picker
  - Submit button
  - History table below
- **Right Panel**: Water logging
  - Amount in liters (decimal)
  - Date picker
  - Submit button
  - Progress bar (3L goal)
  - Percentage display
  - History table below
- **Calculations**: Sums all entries for today

### Profile Page (`/profile/`)
- **Purpose**: Manage personal information and health metrics
- **Left Panel**: Edit form
  - Age (integer)
  - Height in cm (decimal)
  - Weight in kg (decimal)
  - Fitness goal (text)
  - Save button
- **Right Panel**: BMI calculator
  - Large BMI number display
  - Color-coded category card
  - Health recommendation
  - BMI reference guide
  - Shows placeholder if no height/weight

---

## 🔐 Security Features

1. **CSRF Protection**: All forms include `{% csrf_token %}`
2. **Password Hashing**: Django's built-in password hashing (PBKDF2)
3. **Login Required**: Protected views use `@login_required` decorator
4. **User Isolation**: All queries filter by `request.user`
5. **SQL Injection Prevention**: Django ORM prevents SQL injection
6. **XSS Protection**: Django templates auto-escape HTML

---

## 📈 Future Enhancement Ideas

1. **Charts**: Weekly/monthly progress graphs using Chart.js
2. **Goals**: Set and track calorie/water/workout goals
3. **Exercise Library**: Predefined exercises with instructions
4. **Social Features**: Share progress with friends
5. **Mobile App**: React Native or Flutter version
6. **Export Data**: Download workout/nutrition data as CSV
7. **Reminders**: Email/push notifications for logging
8. **Photos**: Progress photos with before/after comparisons
9. **Meal Plans**: Pre-built meal plans with calorie counts
10. **Workout Programs**: Structured training programs

---

## 🐛 Troubleshooting

### Common Issues

1. **Static files warning**
   - Create `static` folder in project root
   - Or remove STATICFILES_DIRS from settings.py

2. **Database locked error**
   - Close any programs accessing db.sqlite3
   - Restart development server

3. **Template not found**
   - Ensure templates folder exists in project root
   - Check TEMPLATES DIRS in settings.py

4. **Import errors**
   - Verify all dependencies installed: `pip install -r requirements.txt`
   - Check Python version: `python --version`

5. **Dark mode not persisting**
   - Check browser's localStorage is enabled
   - Clear browser cache and try again

---

## 📝 Code Quality

- **PEP 8 Compliance**: Python code follows PEP 8 style guide
- **DRY Principle**: Base template reduces code duplication
- **Separation of Concerns**: Models, views, templates separated
- **Meaningful Names**: Variables and functions clearly named
- **Comments**: Key sections documented
- **Error Handling**: Form validation and error messages

---

## 🎓 Learning Outcomes

This project demonstrates:
- Django MVT (Model-View-Template) architecture
- Database relationships (One-to-One, Foreign Key)
- User authentication and authorization
- Form handling and validation
- Template inheritance and context passing
- CSS framework integration (Tailwind)
- Responsive web design
- Dark mode implementation
- Database aggregation and queries
- Date/time handling in Python
- RESTful URL design

---

## 📄 License

This project is created for educational and portfolio purposes.

---

## 👨‍💻 Developer Notes

- **Framework**: Django 6.0.2
- **Python Version**: 3.8+
- **Database**: SQLite (development), can migrate to PostgreSQL for production
- **Frontend**: HTML5, Tailwind CSS 3.x, Vanilla JavaScript
- **Deployment Ready**: Can be deployed to Heroku, PythonAnywhere, or AWS

---

## 🎯 Project Goals Achieved

✅ Gym-themed login & signup with modern UI  
✅ Secure authentication using Django auth  
✅ Dashboard with profile and daily summary  
✅ Workout logging with history table  
✅ Calorie & water tracking with progress bar  
✅ BMI calculator with health categories  
✅ Dark/light mode toggle  
✅ Clean architecture and aesthetic UI  
✅ Portfolio-ready codebase  
✅ Real-world usability  

---

**IronForge** - Built with 💪 and Django
