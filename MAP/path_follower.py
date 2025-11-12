import time, math
from config import EMERGENCY_STOP_DISTANCE_CM, GRID_RESOLUTION_CM
from odometry import OdometryTracker
from path_planner import OCCUPIED
from mapping import set_servo_angle  # To control the servo
# Import all sensor functions
from ultrasonic_reader import get_distance_left, get_distance_right, get_distance_back
from lidar_reader import get_distance_tfluna

KP_TURN = 1.5;
BASE_SPEED_PWM = 30;
WAYPOINT_TOLERANCE_CM = 15


def follow_path(odom_tracker, path, robot_map, grid_resolution):
    """Moves the robot along a path, with 360-degree obstacle avoidance."""
    if not path: return False

    print("   -> Setting servo forward for obstacle avoidance.")
    set_servo_angle(90)  # Point LiDAR forward
    time.sleep(0.5)  # Wait for servo

    for (r, c) in path[1:]:  # Skip first point (current location)
        target_x = c * grid_resolution + (grid_resolution / 2)
        target_y = r * grid_resolution + (grid_resolution / 2)

        while True:
            # --- 360-DEGREE SAFETY CHECK ---
            dist_F = get_distance_tfluna()
            dist_L = get_distance_left()
            dist_R = get_distance_right()

            # Check for Front/Side obstacles
            if dist_F <= EMERGENCY_STOP_DISTANCE_CM or \
                    dist_L <= EMERGENCY_STOP_DISTANCE_CM or \
                    dist_R <= EMERGENCY_STOP_DISTANCE_CM:

                print(f"\n🚨 OBSTACLE DETECTED! F:{dist_F:.0f} L:{dist_L:.0f} R:{dist_R:.0f}")
                odom_tracker.motor_controller.stop()

                # Mark the obstacle on the map
                obs_r, obs_c = robot_map.coord_to_grid(odom_tracker.get_pose()[:2])
                if obs_r: robot_map.set_cell(obs_r, obs_c, OCCUPIED)

                return False  # Path failed, must re-plan

            # Get current pose
            current_x, current_y, current_theta_deg = odom_tracker.update_pose()
            distance_to_target = math.hypot(target_x - current_x, target_y - current_y)

            if distance_to_target < WAYPOINT_TOLERANCE_CM:
                break  # Waypoint reached

            # P-Control for steering
            target_theta_rad = math.atan2(target_y - current_y, target_x - current_x)
            current_theta_rad = math.radians(current_theta_deg)
            error = math.atan2(math.sin(target_theta_rad - current_theta_rad),
                               math.cos(target_theta_rad - current_theta_rad))

            turn_correction = KP_TURN * error

            # Calculate speeds
            pwm_left = BASE_SPEED_PWM - turn_correction
            pwm_right = BASE_SPEED_PWM + turn_correction

            # Clamp speeds
            pwm_left = max(20, min(60, pwm_left))  # Keep speed reasonable
            pwm_right = max(20, min(60, pwm_right))

            odom_tracker.motor_controller.set_wheel_speeds(pwm_left, pwm_right)
            time.sleep(0.05)

    odom_tracker.motor_controller.stop()
    return True  # Path completed