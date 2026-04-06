#!/bin/bash
# Quick Backend Restart Script

echo "=========================================="
echo "Backend Restart Script"
echo "=========================================="
echo ""

# Check if backend is running
echo "Checking if backend is running..."
BACKEND_PID=$(ps aux | grep "start_backend_with_agent.py" | grep -v grep | awk '{print $2}' | head -1)

if [ ! -z "$BACKEND_PID" ]; then
    echo "Found backend process: $BACKEND_PID"
    echo "Stopping backend..."
    kill $BACKEND_PID
    sleep 2
    echo "Backend stopped."
else
    echo "Backend not running."
fi

echo ""
echo "Starting backend..."
cd /e/hk_5/production
python start_backend_with_agent.py &

echo ""
echo "Waiting for backend to start..."
sleep 5

echo ""
echo "Testing health endpoint..."
curl -s http://localhost:8001/health | python -m json.tool

echo ""
echo "=========================================="
echo "Backend restarted!"
echo "Now refresh dashboard: http://localhost:3000/dashboard"
echo "=========================================="
