# 🚀 Quick GitHub Setup

## Step 1: Create GitHub Repository

1. Go to https://github.com and sign in
2. Click the "+" icon → "New repository"
3. Repository name: `weather-fishing-bot`
4. Description: "Weather Fishing Bot for Fishing Expo SA"
5. Choose: **Public** (or Private)
6. **DO NOT** check "Initialize with README"
7. Click "Create repository"

## Step 2: Push Your Code

Run these commands in your terminal:

```bash
cd /Users/johnnychauque/weather-fishing-bot

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Weather Fishing Bot for Fishing Expo SA"

# Add your GitHub repository (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/weather-fishing-bot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 3: Verify

Visit your repository on GitHub to see your code!

## Authentication

If you get authentication errors:
- Use a Personal Access Token instead of password
- Or set up SSH keys (recommended)

### Create Personal Access Token:
1. GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
2. Generate new token
3. Select scopes: `repo` (full control)
4. Use token as password when pushing

