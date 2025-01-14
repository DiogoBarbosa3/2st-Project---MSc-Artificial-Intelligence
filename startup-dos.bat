@echo off

:: Step 1: Run the Machine Learning API in the background
echo Running the Machine Learning API...
set PYTHONPATH=%cd%
start /B python machine_learning_module\api\main.py

:: Step 2: Run the Scheduling API in the background
echo Running Scheduling API...
set PYTHONPATH=%cd%
start /B python scheduling_module\app\main.py

:: Step 3: Move to the Frontend directory and start the application
echo Switching to Frontend directory and running npm start...
cd frontend
npm start

echo Script completed successfully!
pause