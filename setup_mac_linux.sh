#!/bin/bash
echo ""
echo " ====================================================="
echo "  MDDS - Malicious Domain Detection System"
echo "  MCA Final Year Project - Setup Script"
echo " ====================================================="
echo ""

echo " [1/3]  Installing Python packages..."
pip install -r requirements.txt || { echo "ERROR: pip failed"; exit 1; }

echo ""
echo " [2/3]  Generating training dataset..."
python generate_dataset.py || { echo "ERROR: Dataset generation failed"; exit 1; }

echo ""
echo " [3/3]  Training ML model (takes ~30 seconds)..."
python backend/train.py || { echo "ERROR: Training failed"; exit 1; }

echo ""
echo " ====================================================="
echo "  Setup complete!"
echo ""
echo "  NOW DO THIS:"
echo "  1. Run:   python backend/app.py"
echo "  2. Open:  frontend/index.html  in your browser"
echo " ====================================================="
echo ""
