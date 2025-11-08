#!/bin/bash

# GitHub Repository Setup Script
# This script helps you push your code to GitHub

echo "🚀 GitHub Repository Setup"
echo "=========================="
echo ""

# Check if we're in a git repository
if [ ! -d ".git" ]; then
    echo "❌ Error: Not in a git repository"
    exit 1
fi

# Check current status
echo "📋 Current repository status:"
git status --short
echo ""

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ Error: GitHub username is required"
    exit 1
fi

# Repository name
REPO_NAME="weather-app-ams360-integration"

echo ""
echo "🔧 Setting up remote repository..."
echo "Repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"

# Add remote origin
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git" 2>/dev/null || {
    echo "⚠️  Remote origin already exists, updating..."
    git remote set-url origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"
}

echo ""
echo "📤 Ready to push to GitHub!"
echo ""
echo "Next steps:"
echo "1. Go to https://github.com/new"
echo "2. Create a repository named: $REPO_NAME"
echo "3. Make it public and DO NOT initialize with README"
echo "4. Run: git push -u origin main"
echo ""
echo "Or run this command now if you've already created the repository:"
echo "git push -u origin main"
echo ""

# Ask if user wants to push now
read -p "Have you created the GitHub repository? Push now? (y/N): " PUSH_NOW

if [[ $PUSH_NOW =~ ^[Yy]$ ]]; then
    echo ""
    echo "🚀 Pushing to GitHub..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Successfully pushed to GitHub!"
        echo "🌐 Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
        echo "📱 To enable GitHub Pages, go to repository Settings → Pages"
    else
        echo ""
        echo "❌ Push failed. Please check:"
        echo "1. Repository exists on GitHub"
        echo "2. Repository name is correct: $REPO_NAME"
        echo "3. You have push permissions"
    fi
else
    echo ""
    echo "📝 Manual push command:"
    echo "git push -u origin main"
fi

echo ""
echo "🎉 Setup complete!"