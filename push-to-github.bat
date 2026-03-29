@echo off
REM Push to GitHub script for ai-idea-generator-skill

echo ========================================
echo Pushing to GitHub: ai-idea-generator-skill
echo ========================================
echo.

cd /d %~dp0

REM Check if gh CLI is available
where gh >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [1/3] Found gh CLI - creating GitHub repository...
    gh repo create KJ-AIML/ai-idea-generator-skill --public --push
    if %ERRORLEVEL% EQU 0 (
        echo.
        echo SUCCESS! Repository created and pushed.
        echo.
        echo Installation command:
        echo   npx skills add KJ-AIML/ai-idea-generator-skill
        echo.
        echo Repository URL:
        echo   https://github.com/KJ-AIML/ai-idea-generator-skill
        echo.
    ) else (
        echo.
        echo gh repo create failed. Trying manual push...
        goto manual_push
    )
) else (
    echo [INFO] gh CLI not found. Using manual push method.
    goto manual_push
)

goto end

:manual_push
echo.
echo [1/3] Creating remote origin...
git remote add origin https://github.com/KJ-AIML/ai-idea-generator-skill.git 2>nul || git remote set-url origin https://github.com/KJ-AIML/ai-idea-generator-skill.git

echo [2/3] Renaming branch to main...
git branch -M main

echo [3/3] Pushing to GitHub...
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo SUCCESS! Pushed to GitHub.
    echo.
    echo Installation command:
    echo   npx skills add KJ-AIML/ai-idea-generator-skill
    echo.
    echo Repository URL:
    echo   https://github.com/KJ-AIML/ai-idea-generator-skill
    echo.
) else (
    echo.
    echo ========================================
    echo MANUAL STEP REQUIRED
    echo ========================================
    echo.
    echo The repository doesn't exist on GitHub yet.
    echo.
    echo Please do ONE of the following:
    echo.
    echo Option 1: Using GitHub CLI
    echo   gh repo create KJ-AIML/ai-idea-generator-skill --public --push
    echo.
    echo Option 2: Using GitHub Web UI
    echo   1. Visit: https://github.com/new
    echo   2. Repository name: ai-idea-generator-skill
    echo   3. Organization: KJ-AIML
    echo   4. Visibility: Public
    echo   5. Click "Create repository"
    echo   6. Then run: git push -u origin main
    echo.
    echo ========================================
)

:end
pause
