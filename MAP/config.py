# --- PHYSICAL/CALIBRATION CONSTANTS ---
GRID_RESOLUTION_CM = 10
GRID_WIDTH_CELLS = 50   # 5m x 5m map
GRID_HEIGHT_CELLS = 50
TRACK_WIDTH_CM = 18.0      #TODO 6 **MEASURE THIS**
INITIAL_ROBOT_X_CM = 250.0  # Start in the center of the 5m map change to 25 if in WALL
INITIAL_ROBOT_Y_CM = 250.0

# --- MOTOR CONTROL CALIBRATION (MUST BE CALIBRATED) ---
CALIBRATION_SLOPE = 0.45   #TODO 5 **CALIBRATE THIS**
CALIBRATION_OFFSET = 2.0   # **CALIBRATE THIS**

# --- PIN DEFINITIONS (BCM Numbering) ---
# L298N Motor A (Left)
ENA = 11; IN1 = 13; IN2 = 15
# L298N Motor B (Right)
ENB = 29; IN3 = 31; IN4 = 7
# LiDAR Servo
SERVO_PIN = 32

# --- HC-SR04 SENSORS (3x) ---
# Left Sensor
TRIG_L = 36
ECHO_L = 38
# Right Sensor
TRIG_R = 40
ECHO_R = 37
# Back Sensor
TRIG_B = 35
ECHO_B = 28

## TF LUNA LIDAR ##
# TX - 8
# RX - 10
## IMU
# SDA - 3
# SCL - 5

# --- NAVIGATION/SAFETY CONSTANTS ---
EMERGENCY_STOP_DISTANCE_CM = 15 # HC-SR04 stop distance #todo if necessary

