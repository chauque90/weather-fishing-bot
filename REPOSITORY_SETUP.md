# 📦 Repository Setup Guide

## Platform Recommendation

### 🏆 Recommended: **GitHub**

**Why GitHub?**
- ✅ Most popular and widely used
- ✅ Excellent free tier (unlimited public repos, private repos available)
- ✅ Great integrations (Heroku, Netlify, Vercel, etc.)
- ✅ Easy deployment integrations
- ✅ Large community and resources
- ✅ GitHub Actions for CI/CD (free for public repos)
- ✅ GitHub Pages for documentation
- ✅ Easy collaboration

**Alternative: GitLab**
- ✅ Free CI/CD included
- ✅ Unlimited private repos
- ✅ Self-hosting option available
- ⚠️ Smaller community than GitHub

**Alternative: Bitbucket**
- ✅ Free private repos
- ✅ Good for small teams
- ⚠️ Less popular than GitHub/GitLab

## Setup Instructions

### Option 1: GitHub (Recommended)

#### Step 1: Create GitHub Repository

1. Go to [GitHub.com](https://github.com)
2. Sign up or log in
3. Click the "+" icon → "New repository"
4. Repository name: `weather-fishing-bot` (or your preferred name)
5. Description: "Weather Fishing Bot for Fishing Expo SA - Get perfect fishing conditions"
6. Choose: **Public** (or Private if you prefer)
7. **DO NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

#### Step 2: Initialize Git and Push

```bash
cd /Users/johnnychauque/weather-fishing-bot

# Initialize git (if not already initialized)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Weather Fishing Bot for Fishing Expo SA"

# Add remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/weather-fishing-bot.git

# Push to GitHub
git branch -M main
git push -u origin main
```

#### Step 3: Set Up GitHub Repository Settings

1. Go to your repository on GitHub
2. Settings → Secrets and variables → Actions
3. Add repository secrets:
   - `WEATHER_API_KEY` - Your OpenWeatherMap API key
   - (For CI/CD if you set it up later)

### Option 2: GitLab

#### Step 1: Create GitLab Repository

1. Go to [GitLab.com](https://gitlab.com)
2. Sign up or log in
3. Click "New project" → "Create blank project"
4. Project name: `weather-fishing-bot`
5. Visibility: **Public** or **Private**
6. **DO NOT** initialize with README
7. Click "Create project"

#### Step 2: Initialize Git and Push

```bash
cd /Users/johnnychauque/weather-fishing-bot

# Initialize git (if not already initialized)
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Weather Fishing Bot for Fishing Expo SA"

# Add remote repository (replace YOUR_USERNAME with your GitLab username)
git remote add origin https://gitlab.com/YOUR_USERNAME/weather-fishing-bot.git

# Push to GitLab
git branch -M main
git push -u origin main
```

## Quick Setup Script

Run this script to set up your repository:

```bash
# Make sure you're in the project directory
cd /Users/johnnychauque/weather-fishing-bot

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Weather Fishing Bot for Fishing Expo SA"

# Add your remote (replace with your repository URL)
# For GitHub:
git remote add origin https://github.com/YOUR_USERNAME/weather-fishing-bot.git

# Or for GitLab:
# git remote add origin https://gitlab.com/YOUR_USERNAME/weather-fishing-bot.git

# Push to repository
git branch -M main
git push -u origin main
```

## Repository Structure

Your repository will include:

```
weather-fishing-bot/
├── app.py                 # Main application
├── wsgi.py                # WSGI entry point
├── config.py              # Configuration
├── gunicorn_config.py     # Gunicorn config
├── requirements.txt       # Dependencies
├── Procfile              # Heroku deployment
├── .env.example          # Environment template
├── .gitignore            # Git ignore rules
├── templates/            # HTML templates
├── static/               # CSS, JS, images
├── README.md             # Main documentation
├── DEPLOYMENT.md         # Deployment guide
└── ...                   # Other files
```

## Important: Never Commit Secrets!

✅ **DO commit:**
- `.env.example` (template without real keys)
- Code files
- Configuration files (without secrets)
- Documentation

❌ **DON'T commit:**
- `.env` (contains API keys)
- `.env.production`
- `venv/` (virtual environment)
- `__pycache__/`
- `*.log` files

The `.gitignore` file is already configured to exclude these.

## Branch Strategy

Recommended branches:
- `main` - Production-ready code
- `develop` - Development branch
- `feature/*` - Feature branches

## Deployment Integration

### GitHub + Heroku

1. Connect GitHub repo to Heroku
2. Enable automatic deploys
3. Set environment variables in Heroku dashboard

### GitHub + Vercel/Netlify

1. Connect GitHub repo
2. Configure build settings
3. Set environment variables
4. Deploy automatically on push

### GitLab CI/CD

GitLab includes free CI/CD:
1. Create `.gitlab-ci.yml`
2. Configure deployment pipeline
3. Set environment variables in GitLab CI/CD settings

## Collaboration

### Adding Collaborators

**GitHub:**
1. Repository → Settings → Collaborators
2. Add collaborator by username or email

**GitLab:**
1. Project → Members
2. Add member with appropriate role

## Best Practices

1. ✅ **Commit often** - Small, frequent commits
2. ✅ **Write clear commit messages**
3. ✅ **Use branches** for features
4. ✅ **Keep `.env` out of git**
5. ✅ **Update README** with setup instructions
6. ✅ **Use tags** for versions
7. ✅ **Enable branch protection** for main branch

## Troubleshooting

### Authentication Issues

**GitHub:**
- Use Personal Access Token instead of password
- Or use SSH keys

**GitLab:**
- Use Personal Access Token
- Or use SSH keys

### Push Rejected

```bash
# If remote has changes you don't have:
git pull origin main --rebase
git push origin main
```

### Wrong Remote URL

```bash
# Check current remote
git remote -v

# Change remote URL
git remote set-url origin NEW_URL
```

## Next Steps

After setting up your repository:

1. ✅ Push your code
2. ✅ Add README with setup instructions
3. ✅ Set up deployment (Heroku, Vercel, etc.)
4. ✅ Configure environment variables
5. ✅ Set up CI/CD (optional)
6. ✅ Add collaborators (if needed)

## Support

- GitHub Docs: https://docs.github.com
- GitLab Docs: https://docs.gitlab.com
- Git Basics: https://git-scm.com/doc

