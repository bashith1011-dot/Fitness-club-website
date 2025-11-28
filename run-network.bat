@echo off
title Fitness Club Website - Network Sharing
echo Starting Fitness Club Website for Network Access...
echo.
echo YOUR WEBSITE IS NOW ACCESSIBLE AT:
echo Local: http://localhost:5000
echo Network: http://%COMPUTERNAME%:5000
echo.
echo Others on the same network can access using the Network URL
echo Press Ctrl+C to stop the server
echo.
.\venv\Scripts\activate
python app.py
pause
