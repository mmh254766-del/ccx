#!/bin/bash
# deploy.sh

echo "🚀 Starting CardForge API deployment to Render..."

# 1. Git push to trigger auto-deploy
echo "📦 Pushing to GitHub..."
git add .
git commit -m "Deploy to Render"
git push origin main

echo "✅ Code pushed successfully!"

# 2. Wait for deployment
echo "⏳ Waiting for Render deployment..."
sleep 10

# 3. Get deployment status
echo "📊 Checking deployment status..."
# Add your Render API key for automation
# RENDER_API_KEY="your_render_api_key"
# curl -s -H "Authorization: Bearer $RENDER_API_KEY" \
#   "https://api.render.com/v1/services/YOUR_SERVICE_ID/deploys" | jq .

echo "🎉 Deployment initiated! Check Render dashboard for progress."
echo "🌐 Your API will be available at: https://cardforge-api.onrender.com"