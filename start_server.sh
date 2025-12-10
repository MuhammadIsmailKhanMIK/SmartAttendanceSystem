#!/bin/bash

echo "========================================"
echo "Face Recognition System - Server Start"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -f "venv/bin/activate" ]; then
    echo "Virtual environment not found!"
    echo "Please run: python setup.py"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Change to backend directory
cd backend

# Start the server
echo ""
echo "Starting server..."
echo "Open http://localhost:5000 in your browser"
echo "Press Ctrl+C to stop"
echo ""
python run.py

