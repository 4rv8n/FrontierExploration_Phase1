#todo 0:
USe voltage divider on HC SR04
Connect the ECHO pin from the HC-SR04 to one end of the 1kΩ resistor.

Connect the other end of the 1kΩ resistor to your Pi's GPIO pin (e.g., ECHO_L, ECHO_R, ECHO_B).

Also connect that same point (the middle point between the 1kΩ resistor and the Pi pin) to one end of the 2kΩ resistor.

Connect the other end of the 2kΩ resistor to a Ground (GND) pin on the Pi.

Echo Pin Configuration
Rasp pi----1kohms----Echo
         |
       2kohms
         |
       Ground

##from config
-TRACK_WIDTH_CM = distance between the center of your left drive wheel and the center of your right drive wheel.

-CALIBRATION_SLOPE = 0.45 and CALIBRATION_OFFSET = 2.0
Run the motor_calibration_test.py script.
It will give you a list of PWM values
and their corresponding measured speeds cm/s.
These numbers define the slope m
and y-intercept b of the line in the equation
y=mx+b
y is speed and x is PWM).

CALIBRATION_SLOPE is your m, and CALIBRATION_OFFSET is your b.


BASH Terminal
1. sudo raspi-config
 - Navigate the menu and enable the interfaces:
Interfacing Options - P3 I2C = Yes (Required for BNO055)
Interfacing Options - P6 Serial Port
Would you like a login shell to be accessible over serial? - No (This frees up the port for your TF LUNA)
Would you like the serial port hardware to be enabled? - Yes (Required for TF LUNA)


Navigate to 3 Interface Options and press Enter.

For the BNO055 (IMU):

Go to I4 I2C.

Select <Yes> when it asks "Would you like the ARM I2C interface to be enabled?".

For the TF Luna (LiDAR):

Go to I6 Serial Port.

When it asks "Would you like a login shell to be accessible over serial?", select <No>.

When it asks "Would you like the serial port hardware to be enabled?", select <Yes>.

Select <Finish> and reboot your Raspberry Pi if it asks.

sudo reboot

2.
Libraries for BNO055, TF-LUNA, HC-SR04
sudo pip3 install adafruit-circuitpython-bno055 adafruit-blinka or pip3 install adafruit-circuitpython-bno055
sudo pip3 install pyserial
sudo pip3 install RPi.GPIO
sudo pip3 install RPi.GPIO statistics

or RUN setup_robot.sh
make it executable (chmod +x setup_robot.sh),
and then run it (./setup_robot.sh)