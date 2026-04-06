@echo off
echo Testing Backend Health Endpoint...
echo.
curl -s http://localhost:8001/health
echo.
echo.
echo If you see "database", "gmail", "whatsapp" fields above, backend is updated!
echo If not, backend needs restart.
pause
