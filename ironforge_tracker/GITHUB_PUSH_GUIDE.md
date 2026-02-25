# How to Push IronForge to GitHub

## 📋 Prerequisites

1. **Git installed** - Check with: `git --version`
   - If not installed, download from: https://git-scm.com/downloads

2. **GitHub account** - Create one at: https://github.com/signup

---

## 🚀 Step-by-Step Guide

### Step 1: Initialize Git Repository

Open your terminal in the project directory and run:

```bash
git init
```

This creates a new Git repository in your project folder.

---

### Step 2: Configure Git (First Time Only)

Set your name and email (use your GitHub email):

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

---

### Step 3: Add Files to Git

Add all project files to staging:

```bash
git add .
```

This stages all files for commit. The `.gitignore` file will automatically exclude unnecessary files like `db.sqlite3`, `__pycache__`, etc.

---

### Step 4: Create First Commit

Commit the staged files:

```bash
git commit -m "Initial commit: IronForge fitness tracking application"
```

---

### Step 5: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `ironforge-fitness-tracker` (or your preferred name)
3. Description: "Django-based fitness tracking web application for gym enthusiasts"
4. Choose **Public** (for portfolio) or **Private**
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **Create repository**

---

### Step 6: Connect Local Repository to GitHub

Copy the commands from GitHub (they'll look like this):

```bash
git remote add origin https://github.com/YOUR_USERNAME/ironforge-fitness-tracker.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

---

### Step 7: Push to GitHub

```bash
git push -u origin main
```

You may be prompted to enter your GitHub credentials:
- **Username**: Your GitHub username
- **Password**: Use a Personal Access Token (not your password)

---

## 🔑 Creating Personal Access Token (If Needed)

If GitHub asks for a password:

1. Go to: https://github.com/settings/tokens
2. Click **Generate new token** → **Generate new token (classic)**
3. Note: "IronForge project"
4. Expiration: Choose duration (90 days recommended)
5. Select scopes: Check **repo** (full control of private repositories)
6. Click **Generate token**
7. **COPY THE TOKEN** (you won't see it again!)
8. Use this token as your password when pushing

---

## 📝 Complete Command Sequence

Here's the full sequence of commands:

```bash
# Step 1: Initialize Git
git init

# Step 2: Configure Git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Step 3: Add all files
git add .

# Step 4: Create first commit
git commit -m "Initial commit: IronForge fitness tracking application"

# Step 5: Add remote repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/ironforge-fitness-tracker.git

# Step 6: Rename branch to main
git branch -M main

# Step 7: Push to GitHub
git push -u origin main
```

---

## 🔄 Future Updates

After making changes to your project:

```bash
# Check what files changed
git status

# Add changed files
git add .

# Commit with descriptive message
git commit -m "Add calorie calculator feature"

# Push to GitHub
git push
```

---

## 📂 What Gets Pushed

✅ **Included** (will be pushed):
- All Python files (.py)
- HTML templates
- Forms, models, views
- README and documentation
- requirements.txt
- .gitignore file

❌ **Excluded** (in .gitignore):
- `db.sqlite3` (database file)
- `__pycache__/` (Python cache)
- `*.pyc` (compiled Python)
- `.vscode/` (IDE settings)
- `venv/` or `env/` (virtual environment)
- `media/` (us