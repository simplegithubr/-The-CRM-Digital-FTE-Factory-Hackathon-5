@echo off
echo ==========================================
echo Backend Restart Script
echo ==========================================
echo.

echo [1/4] Stopping old backend...
taskkill /F /IM python.exe /FI "WINDOWTITLE eq *start_backend_with_agent*" 2>nul
timeout /t 2 /nobreak >nul

echo [2/4] Starting new backend...
cd /d E:\hk_5\production
start "Backend Server" python start_backend_with_agent.py

echo [3/4] Waiting for backend to start...
timeout /t 8 /nobreak >nul

echo [4/4] Testing health endpoint...
curl -s http://localhost:8001/health
echo.
echo.

echo ==========================================
echo Backend restarted successfully!
echo.
echo Now do these steps:
echo 1. Go to: http://localhost:3000/dashboard
echo 2. Press F5 to refresh
echo 3. Check if PostgreSQL and WhatsApp show green
echo ==========================================
echo.
pause
