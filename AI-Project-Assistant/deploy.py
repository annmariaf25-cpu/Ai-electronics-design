#!/usr/bin/env python
"""
Quick deployment helper - Creates a public link using pyngrok or provides Render deployment steps
"""

import sys
import subprocess

def deploy_with_render():
    """Print Render deployment instructions"""
    instructions = """
╔════════════════════════════════════════════════════════════════╗
║         DEPLOY TO RENDER (FREE TIER - 5 MINUTES)              ║
╚════════════════════════════════════════════════════════════════╝

STEP 1: Push to GitHub (if not already done)
────────────────────────────────────────────
1. Create a GitHub account: https://github.com/signup
2. Create a new repo named 'ai-assistant'
3. Push this project:
   
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   git init
   git add .
   git commit -m "AI Project Assistant"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/ai-assistant.git
   git push -u origin main

STEP 2: Deploy to Render
────────────────────────
1. Go to https://render.com/signup
2. Sign up (free account)
3. Click "New +" → "Web Service"
4. Connect your GitHub account
5. Select "ai-assistant" repo
6. Fill in these settings:
   - Name: ai-assistant
   - Runtime: Python
   - Build Command: pip install -r requirements.txt
   - Start Command: python run.py
   - Free plan is fine
7. Click "Create Web Service"

STEP 3: Get Your Public Link
──────────────────────────
Wait 2-3 minutes for deployment.
Your public URL will be shown at the top:
   https://ai-assistant-XXXX.onrender.com

✓ That's your live link!

NOTES:
- Free tier sleeps after 15 min of inactivity (takes 30s to wake)
- Upgrade to $7/month for always-on
"""
    print(instructions)

def deploy_with_railway():
    """Print Railway deployment instructions"""
    instructions = """
╔════════════════════════════════════════════════════════════════╗
║       DEPLOY TO RAILWAY (ALTERNATIVE - ALSO FREE)             ║
╚════════════════════════════════════════════════════════════════╝

1. Go to https://railway.app and sign in with GitHub
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Authorize Railway to access your GitHub
5. Select your ai-assistant repo
6. Railway auto-detects Python and deploys automatically
7. Your URL appears in the project settings

Very simple alternative to Render!
"""
    print(instructions)

if __name__ == '__main__':
    print("\n" + "="*60)
    print("ELECTRONIC SYSTEM ARCHITECTURE - DEPLOYMENT OPTIONS")
    print("="*60 + "\n")
    
    deploy_with_render()
    print("\n" + "-"*60 + "\n")
    deploy_with_railway()
    
    print("\n" + "="*60)
    print("LOCAL TESTING: http://127.0.0.1:5000/")
    print("="*60 + "\n")
