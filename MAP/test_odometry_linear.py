import RPi.GPIO as GPIO
import time
from odometry import OdometryTracker
from config import INITIAL_ROBOT_X_CM, INITIAL_ROBOT_Y_CM

TARGET_DISTANCE_CM = 100.0;
TEST_SPEED_PWM = 30;
TOLERANCE_CM = 5.0


def main():
    odom_tracker = None
    try:
        GPIO.setmode(GPIO.BCM)
        print("Initializing Odometry and Motor Systems...")
        odom_tracker = OdometryTracker(initial_x=INITIAL_ROBOT_X_CM, initial_y=INITIAL_ROBOT_Y_CM)

        input(f"Press Enter to drive forward {TARGET_DISTANCE_CM} cm...")

        start_x, start_y, _ = odom_tracker.get_pose()
        distance_traveled = 0.0
        odom_tracker.motor_controller.set_wheel_speeds(TEST_SPEED_PWM, TEST_SPEED_PWM)

        while distance_traveled < TARGET_DISTANCE_CM:
            odom_tracker.update_pose()
            current_x, current_y, _ = odom_tracker.get_pose()
            distance_traveled = ((current_x - start_x) ** 2 + (current_y - start_y) ** 2) ** 0.5
            print(f"Distance Traveled: {distance_traveled:.2f} cm", end='\r')
            time.sleep(0.01)

        odom_tracker.motor_controller.stop()
        print("\n--- Test Results ---")
        physical_measurement = float(input("Physically measure distance traveled (cm): "))
        odometry_error = abs(distance_traveled - TARGET_DISTANCE_CM)

        if odometry_error <= TOLERANCE_CM:
            print(f"✅ Odometry tracking PASSES (Error: {odometry_error:.2f} cm).")
        else:
            print(f"❌ Odometry tracking FAILS (Error: {odometry_error:.2f} cm).")
            print("   -> Action: Re-check CALIBRATION_SLOPE/OFFSET in config.py!")

    except KeyboardInterrupt:
        print("\nTest manually interrupted.")
    finally:
        if odom_tracker: odom_tracker.cleanup()
        GPIO.cleanup()


if __name__ == '__main__':
    main()