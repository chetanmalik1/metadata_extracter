#!/bin/bash
# File: install_dependencies.sh

echo "========================================="
echo "Installing Image Metadata Analyzer"
echo "For Linux (Debian) Systems"
echo "========================================="

# Update system
sudo apt update
# sudo apt upgrade -y ( if needed , just remove "#" symbol , if you are facing any error related to outdated version in your debian based linux . ) 

# Install Python and pip
sudo apt install -y python3 python3-pip python3-venv

# Install image processing libraries
sudo apt install -y libjpeg-dev libtiff-dev libpng-dev libwebp-dev
sudo apt install -y zlib1g-dev libfreetype6-dev liblcms2-dev
sudo apt install -y libopenjp2-7-dev libxcb1-dev

echo "✅ System dependencies installed!"
echo ""

# Create virtual environment ( As pip3 requries a virtual environment to install and run modules ) 
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install --upgrade pip
pip install Flask==2.3.0 Pillow==10.0.0

echo ""
echo "✅ Python packages installed!"
echo ""
echo "========================================="
echo "Installation Complete!"
echo "========================================="
echo ""
echo "To run the tool:"
echo "1. Type source venv/bin/activate"
echo "2. python3 app.py"
echo "3. Open browser: http://localhost:5000"
echo ""
echo "Made  by CHETAN MALIK 😝 "