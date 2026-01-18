#!/bin/bash
# GitHub Setup Script for spotify-tools-integration

echo "======================================================"
echo "GitHub Setup for spotify-tools-integration"
echo "======================================================"
echo ""

# Check if we're in the right directory
if [ ! -f "spotify_integration.py" ]; then
    echo "❌ Error: Must run from spotify-tools-integration directory"
    echo "Usage: cd ~/Projects/spotify-tools-integration && ./setup_github.sh"
    exit 1
fi

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "❌ Error: Git not initialized"
    echo "Run: git init"
    exit 1
fi

# Check if already has remote
if git remote | grep -q origin; then
    echo "✅ Remote 'origin' already exists:"
    git remote get-url origin
    echo ""
    echo "To change it, run:"
    echo "  git remote set-url origin git@github.com:USERNAME/spotify-tools-integration.git"
    exit 0
fi

echo "Setting up GitHub repository..."
echo ""
echo "Options:"
echo "1. Use GitHub CLI (gh) - automatic"
echo "2. Manual setup - I'll give you instructions"
echo ""
read -p "Choose option (1 or 2): " choice

if [ "$choice" = "1" ]; then
    # Check if gh is installed
    if ! command -v gh &> /dev/null; then
        echo "❌ GitHub CLI (gh) is not installed"
        echo ""
        echo "Install it with:"
        echo "  brew install gh"
        echo ""
        echo "Then run this script again."
        exit 1
    fi
    
    # Check if already logged in
    if ! gh auth status &> /dev/null; then
        echo "Please login to GitHub first:"
        gh auth login
    fi
    
    echo ""
    echo "Creating GitHub repository..."
    
    read -p "Make repository public? (y/n): " public
    
    if [ "$public" = "y" ]; then
        visibility="--public"
    else
        visibility="--private"
    fi
    
    gh repo create spotify-tools-integration $visibility \
        --source=. \
        --remote=origin \
        --description="Integration between spotapi and spotdl for authenticated Spotify music downloads"
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Repository created successfully!"
        echo ""
        echo "Pushing to GitHub..."
        git branch -M main
        git push -u origin main
        
        echo ""
        echo "✅ All done!"
        echo ""
        echo "View your repository:"
        gh repo view --web
    else
        echo "❌ Failed to create repository"
        exit 1
    fi
    
elif [ "$choice" = "2" ]; then
    echo ""
    echo "======================================================"
    echo "Manual GitHub Setup Instructions"
    echo "======================================================"
    echo ""
    echo "1. Go to: https://github.com/new"
    echo ""
    echo "2. Fill in:"
    echo "   Repository name: spotify-tools-integration"
    echo "   Description: Integration between spotapi and spotdl for authenticated Spotify music downloads"
    echo "   Public or Private: Your choice"
    echo "   ⚠️  DO NOT initialize with README, .gitignore, or license"
    echo ""
    echo "3. After creating, GitHub will show you commands. Use these:"
    echo ""
    echo "   git branch -M main"
    echo "   git remote add origin git@github.com:YOUR_USERNAME/spotify-tools-integration.git"
    echo "   git push -u origin main"
    echo ""
    echo "4. Add topics on GitHub (optional but recommended):"
    echo "   - spotify"
    echo "   - python"
    echo "   - music-downloader"
    echo "   - spotdl"
    echo "   - spotify-api"
    echo ""
    read -p "Press Enter when you've created the repository on GitHub..."
    echo ""
    read -p "Enter your GitHub username: " username
    
    if [ -z "$username" ]; then
        echo "❌ Username required"
        exit 1
    fi
    
    echo ""
    echo "Setting up remote and pushing..."
    git branch -M main
    git remote add origin "git@github.com:$username/spotify-tools-integration.git"
    
    echo ""
    echo "Pushing to GitHub..."
    git push -u origin main
    
    if [ $? -eq 0 ]; then
        echo ""
        echo "✅ Successfully pushed to GitHub!"
        echo ""
        echo "View your repository at:"
        echo "https://github.com/$username/spotify-tools-integration"
    else
        echo "❌ Push failed"
        echo ""
        echo "Common issues:"
        echo "1. SSH key not set up - see: https://docs.github.com/en/authentication/connecting-to-github-with-ssh"
        echo "2. Wrong username"
        echo "3. Repository doesn't exist yet"
        echo ""
        echo "To retry manually:"
        echo "  git remote set-url origin git@github.com:$username/spotify-tools-integration.git"
        echo "  git push -u origin main"
        exit 1
    fi
    
else
    echo "Invalid choice"
    exit 1
fi

echo ""
echo "======================================================"
echo "🎉 Setup Complete!"
echo "======================================================"
