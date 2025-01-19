#!/bin/bash

echo "Killing the process running on port 8080..."
kill -9 $(lsof -t -i:8080)

# Kill the process running on port 8000
echo "Killing the process running on port 8000..."
kill -9 $(lsof -t -i:8000)

echo "Killing the process running on port 3000..."
kill -9 $(lsof -t -i:3000)

echo "Script completed successfully!"