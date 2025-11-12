#!/bin/bash
#
# setup_robot.sh
# This script installs all necessary system packages and Python libraries
# for the autonomous exploration robot project.
#

echo "--- Starting Robot Setup ---"

# 1. Update your Raspberry Pi's package list
# This ensures you get the latest versions of packages
echo "Updating package lists..."
sudo apt-get update

# 2. Install pip (Python's package manager)
# This is usually pre-installed, but this command confirms it.
echo "Installing pip for Python 3..."
sudo apt-get install python3-pip -y

# 3. Install all required Python libraries
# This single line installs everything you need for all 11 files.
echo "Installing all required Python libraries..."
pip3 install RPi.GPIO adafruit-blinka adafruit-circuitpython-bno055 pyserial numpy matplotlib

echo "--- Setup Complete! ---"
echo ""
echo "CRITICAL NEXT STEP: You must enable I2C and Serial ports."
echo "Run 'sudo raspi-config' and go to 'Interface Options' to enable them."