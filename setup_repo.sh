#!/bin/bash

# Repository Setup Script
# This script helps you set up your Git repository and push to GitHub/GitLab

set -e

echo "📦 Repository Setup Script"
echo "========================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in the project directory
if [ ! -f "app.py" ]; then
    echo "❌ Error: app.py not found. Please run this script from the project root directory."
    exit 1
fi

# Check if git is already initialized
if [ -d ".git" ]; then
    echo "ℹ️  Git repository already initialized"
    git status
else
    echo "🔧 Initializing Git repository..."
    git init
    echo "✅ Git repository initialized"
fi

# Check if .gitignore exists
if [ ! -f ".gitignore" ]; then
    echo "⚠️  Warning: .gitignore not found"
else
    echo "✅ .gitignore found"
fi

# Add all files
echo ""
echo "📝 Adding files to Git..."
git add .

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit"
else
    echo "💾 Creating initial commit..."
    git commit -m "Initial commit: Weather Fishing Bot for Fishing Expo SA"
    echo "✅ Initial commit created"
fi

# Ask user for repository platform
echo ""
echo "Which platform would you like to use?"
echo "1) GitHub (Recommended)"
echo "2) GitLab"
echo "3) Skip (I'll set it up manually)"
read -p "Enter choice [1-3]: " choice

case $choice in
    1)
        echo ""
        echo "📋 GitHub Setup"
        echo "=============="
        echo ""
        echo "1. Go to https://github.com and create a new repository"
        echo "2. DO NOT initialize with README, .gitignore, or license"
        echo "3. Copy the repository URL"
        echo ""
        read -p "Enter your GitHub repository URL: " repo_url
        
        if [ -z "$repo_url" ]; then
            echo "❌ Repository URL cannot be empty"
            exit 1
        fi
        
        # Check if remote already exists
        if git remote | grep -q "^origin$"; then
            echo "⚠️  Remote 'origin' already exists"
            read -p "Do you want to update it? [y/N]: " update_remote
            if [[ $update_remote =~ ^[Yy]$ ]]; then
                git remote set-url origin "$repo_url"
                echo "✅ Remote URL updated"
            fi
        else
            git remote add origin "$repo_url"
            echo "✅ Remote added"
        fi
        
        # Rename branch to main if needed
        current_branch=$(git branch --show-current)
        if [ "$current_branch" != "main" ]; then
            git branch -M main
            echo "✅ Branch renamed to 'main'"
        fi
        
        echo ""
        echo "🚀 Pushing to GitHub..."
        git push -u origin main
        echo ""
        echo "✅ Successfully pushed to GitHub!"
        echo "🌐 View your repository at: $repo_url"
        ;;
    2)
        echo ""
        echo "📋 GitLab Setup"
        echo "=============="
        echo ""
        echo "1. Go to https://gitlab.com and create a new project"
        echo "2. DO NOT initialize with README"
        echo "3. Copy the repository URL"
        echo ""
        read -p "Enter your GitLab repository URL: " repo_url
        
        if [ -z "$repo_url" ]; then
            echo "❌ Repository URL cannot be empty"
            exit 1
        fi
        
        # Check if remote already exists
        if git remote | grep -q "^origin$"; then
            echo "⚠️  Remote 'origin' already exists"
            read -p "Do you want to update it? [y/N]: " update_remote
            if [[ $update_remote =~ ^[Yy]$ ]]; then
                git remote set-url origin "$repo_url"
                echo "✅ Remote URL updated"
            fi
        else
            git remote add origin "$repo_url"
            echo "✅ Remote added"
        fi
        
        # Rename branch to main if needed
        current_branch=$(git branch --show-current)
        if [ "$current_branch" != "main" ]; then
            git branch -M main
            echo "✅ Branch renamed to 'main'"
        fi
        
        echo ""
        echo "🚀 Pushing to GitLab..."
        git push -u origin main
        echo ""
        echo "✅ Successfully pushed to GitLab!"
        echo "🌐 View your repository at: $repo_url"
        ;;
    3)
        echo ""
        echo "⏭️  Skipping remote setup"
        echo ""
        echo "To set up manually:"
        echo "  git remote add origin YOUR_REPOSITORY_URL"
        echo "  git branch -M main"
        echo "  git push -u origin main"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac

echo ""
echo "✅ Repository setup complete!"
echo ""
echo "📚 Next steps:"
echo "  1. Add your API key to the repository secrets (for CI/CD)"
echo "  2. Set up deployment (see DEPLOYMENT.md)"
echo "  3. Add collaborators if needed"
echo "  4. Configure branch protection for main branch"
echo ""

