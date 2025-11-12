# todo 3
#from config
# TRACK_WIDTH_CM = distance between the center of your left drive wheel and the center of your right drive wheel.
#
# CALIBRATION_SLOPE = 0.45 and CALIBRATION_OFFSET = 2.0
# Run the motor_calibration_test.py script.
# It will give you a list of PWM values
# and their corresponding measured speeds cm/s.
# These numbers define the slope m
# and y-intercept b of the line in the equation
# y=mx+b
# y is speed and x is PWM).

# CALIBRATION_SLOPE is your m, and CALIBRATION_OFFSET is your b.
use linear regression online calculator

#todo 1: BASH Terminal
1. sudo raspi-config
 - Navigate the menu and enable the interfaces:
Interfacing Options - P3 I2C = Yes (Required for BNO055)
Interfacing Options - P6 Serial Port
Would you like a login shell to be accessible over serial? - No (This frees up the port for your TF LUNA)
Would you like the serial port hardware to be enabled? - Yes (Required for TF LUNA)

sudo reboot

2. # todo 2
Libraries for BNO055, TF-LUNA, HC-SR04
sudo pip3 install adafruit-circuitpython-bno055 adafruit-blinka or pip3 install adafruit-circuitpython-bno055
sudo pip3 install pyserial
sudo pip3 install RPi.GPIO
sudo pip3 install RPi.GPIO statistics

or RUN setup_robot.sh
make it executable (chmod +x setup_robot.sh),
and then run it (./setup_robot.sh)