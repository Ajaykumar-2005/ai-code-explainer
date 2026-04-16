@echo off
echo ==========================================
echo    GitHub Push Helper
echo ==========================================
echo.
echo 1. Go to: https://github.com/new
echo 2. Create repo: "ai-code-explainer"  
echo 3. Click "Create repository"
echo 4. Copy the commands below and run:
echo.
echo ------------------------------------------
echo git remote add origin https://github.com/YOUR_GITHUB_USERNAME/ai-code-explainer.git
echo git branch -M main
echo git push -u origin main
echo ------------------------------------------
echo.
echo After pushing:
echo 5. Go to https://share.streamlit.io
echo 6. Connect your GitHub
echo 7. Select the repo "ai-code-explainer"
echo 8. Add secret: GROQ_API_KEY
echo 9. Deploy!
echo.
pause