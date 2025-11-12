import RPi.GPIO as GPIO
import time
# Make sure all these files are in your folder
from imu_reader import setup_bno, get_robot_heading, check_calibration_status
from lidar_reader import setup_tfluna, get_distance_tfluna, ser as lidar_ser
from mapping import setup_servo, set_servo_angle, cleanup_servo
from ultrasonic_reader import setup_ultrasonic_sensors, get_distance_left, get_distance_right, get_distance_back


def main():
    try:
        GPIO.setmode(GPIO.BCM)

        print("--- HARDWARE TEST: INITIATING SENSORS ---")
        setup_bno(load_calibration=True)
        setup_tfluna()
        setup_servo(12)  # Use pin 12 from config
        setup_ultrasonic_sensors()
        print("--- ALL SENSORS INITIALIZED ---")

        print("\n--- SERVO TEST ---")
        print("Sweeping 0 -> 180 -> 90. Watch the servo.")
        set_servo_angle(0);
        time.sleep(1)
        set_servo_angle(180);
        time.sleep(1)
        set_servo_angle(90);
        time.sleep(1)
        print("Servo test complete.")

        print("\n--- SENSOR LIVE TEST (Press Ctrl+C to stop) ---")
        while True:
            heading = get_robot_heading()
            lidar_dist = get_distance_tfluna()
            dist_L = get_distance_left()
            dist_R = get_distance_right()
            dist_B = get_distance_back()

            print(f"IMU Heading: {heading:5.1f}° | LiDAR (Front): {lidar_dist:5.1f} cm")
            print(f"ULTRA (Left): {dist_L:5.1f} cm | (Right): {dist_R:5.1f} cm | (Back): {dist_B:5.1f} cm")
            print("--------------------------------------------------")
            time.sleep(0.5)

    except KeyboardInterrupt:
        print("\nTest stopped by user.")
    finally:
        print("Cleaning up all hardware...")
        cleanup_servo()
        if lidar_ser and lidar_ser.is_open: lidar_ser.close()
        GPIO.cleanup()
        print("Cleanup complete.")


if __name__ == '__main__':
    main()