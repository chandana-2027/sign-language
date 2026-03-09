#!/bin/bash

# Setup and run ASL Classifier for macOS/Linux

echo ""
echo "========================================"
echo "ASL Classifier Setup and Execution"
echo "========================================"
echo ""

# Check if Python 3.10 is available
if ! command -v python3.10 &> /dev/null; then
    echo "Error: Python 3.10 is not installed"
    echo "Please install Python 3.10 first"
    exit 1
fi

echo "Found Python:"
python3.10 --version

# Run setup
echo ""
echo "Running environment setup..."
python3.10 setup_env.py

if [ $? -ne 0 ]; then
    echo "Setup failed!"
    exit 1
fi

echo ""
echo "========================================"
echo "Setup completed. Starting ASL Classifier..."
echo "========================================"
echo ""

# Run the classifier
source venv/bin/activate
python asl_classifier.py
