#!/bin/bash

echo "================================"
echo "   Websiteapp - First Setup"
echo "================================"

# Step 1 - Install system dependencies
echo ""
echo "[1/5] Installing python3-venv and pip..."
sudo apt install python3-venv python3-pip -y

# Step 2 - Create virtual environment
echo ""
echo "[2/5] Creating virtual environment..."
python3 -m venv venv

# Step 3 - Activate virtual environment
echo ""
echo "[3/5] Activating virtual environment..."
source venv/bin/activate

# Step 4 - Install Python packages
echo ""
echo "[4/5] Installing Flask and Flask-CORS..."
pip install flask flask-cors

# Step 5 - Run the app
echo ""
echo "[5/5] Starting the app..."
echo ""
echo "================================"
echo " DB will be created as users.db"
echo " Open http://127.0.0.1:5000"
echo "================================"
echo ""
python3 app.py