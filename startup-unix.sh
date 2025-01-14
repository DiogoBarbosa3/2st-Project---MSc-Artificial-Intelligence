#!/bin/bash
echo "Running the Machine Learning API..."
PYTHONPATH=$(pwd) python3 machine_learning_module/api/main.py &


echo "Switching to second directory and running Scheduling API..."
PYTHONPATH=$(pwd) python3 scheduling_module/app/main.py &

echo "Switching to third directory and running Frontend..."
cd frontend || exit
npm start

echo "Script completed successfully!"