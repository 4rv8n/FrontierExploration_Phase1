import RPi.GPIO as GPIO
import time, math
from config import SERVO_PIN, GRID_RESOLUTION_CM
from lidar_reader import get_distance_tfluna
from odometry import OdometryTracker
from path_planner import UNKNOWN, FREE, OCCUPIED

# --- NEW TUNING VARIABLE ---
# Set the maximum range (in cm) to mark an obstacle.
# Anything beyond this is considered 'too far' to worry about now.
# 300cm = 3 meters. This is a good starting point for a classroom.
MAX_MAPPING_RANGE_CM = 100 #Todo change if necessary

servo_pwm = None; PWM_FREQ = 50

def setup_servo(pin):
    global servo_pwm
    GPIO.setup(pin, GPIO.OUT);
    servo_pwm = GPIO.PWM(pin, PWM_FREQ)
    servo_pwm.start(0);
    print("   - Servo Initialized.")


def set_servo_angle(angle):
    duty = max(2.5, min(12.5, angle / 18.0 + 2.5))
    if servo_pwm: servo_pwm.ChangeDutyCycle(duty)
    time.sleep(0.3)  # Wait for servo to move


def cleanup_servo():
    if servo_pwm: set_servo_angle(90); time.sleep(0.5); servo_pwm.stop()


def update_map_with_scan(robot_map, odom_tracker: OdometryTracker):
    """
    Performs a 180-degree scan and updates the map with ray casting.
    """
    print("   -> Scanning environment (180 degrees)...")
    robot_x, robot_y, robot_heading_deg = odom_tracker.get_pose()

    for servo_angle in range(0, 181, 10):  # 10-degree steps
        set_servo_angle(servo_angle)
        distance_cm = get_distance_tfluna()

        # Ignore totally invalid readings (e.g., 0 or 999)
        if distance_cm < 5:
            continue

        relative_angle = servo_angle - 90
        absolute_angle_deg = (robot_heading_deg + relative_angle) % 360
        angle_rad = math.radians(absolute_angle_deg)

        # --- Ray Casting for FREE Space ---
        # We still mark space as FREE all the way to the obstacle,
        # even if it's far away. This is important.
        max_free_range = int(distance_cm)
        for dist_step in range(0, max_free_range, GRID_RESOLUTION_CM):
            x = robot_x + dist_step * math.cos(angle_rad)
            y = robot_y + dist_step * math.sin(angle_rad)
            r, c = robot_map.coord_to_grid(x, y)
            if r is not None: robot_map.set_cell(r, c, FREE)

        # --- MODIFIED OBSTACLE MARKING ---
        # Only mark 'OCCUPIED' if the hit is valid AND
        # within our new, shorter mapping range.
        if 5 < distance_cm < MAX_MAPPING_RANGE_CM:
            x_obs = robot_x + distance_cm * math.cos(angle_rad)
            y_obs = robot_y + distance_cm * math.sin(angle_rad)
            r_obs, c_obs = robot_map.coord_to_grid(x_obs, y_obs)
            if r_obs is not None:
                robot_map.set_cell(r_obs, c_obs, OCCUPIED)

    set_servo_angle(90);
    print("   -> Scan complete.")