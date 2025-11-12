#todo 4 To get "CALIBRATION_SLOPE" and "CALIBRATION_OFFSET"

import RPi.GPIO as GPIO
import time
# You must create a temporary motor_control.py file with just the class
# or ensure the real one is in the same folder, along with config.py
from motor_control import MotorController

# --- CONFIGURATION ---
TEST_PWM_VALUES = [30, 40, 50, 60, 70, 80]  # Duty Cycles to test (0-100)
TEST_DURATION_SECONDS = 5.0  # Run time for each test


def run_calibration_test():
    try:
        GPIO.setmode(GPIO.BCM)
        motor_controller = MotorController()
        print("--- Motor Speed Calibration Test ---")
        results = []
        for pwm in TEST_PWM_VALUES:
            input(f"\nPress Enter to start test for PWM={pwm}. Place robot at start line.")
            print(f"-> Running motors at {pwm}% PWM for {TEST_DURATION_SECONDS} seconds...")
            motor_controller.set_wheel_speeds(pwm, pwm)
            time.sleep(TEST_DURATION_SECONDS)
            motor_controller.stop()

            distance = float(input("Enter measured distance (in cm): "))
            speed = distance / TEST_DURATION_SECONDS
            results.append((pwm, speed))
            print(f"   Result: PWM={pwm}, Speed={speed:.2f} cm/s")

        print("\n--- Final Calibration Data ---")
        print("PWM, Speed (cm/s)")
        for pwm, speed in results: print(f"{pwm}, {speed:.2f}")
        print("\nUse this data to calculate your SLOPE and OFFSET in config.py")

    except KeyboardInterrupt:
        print("\nTest interrupted.")
    finally:
        GPIO.cleanup()


if __name__ == '__main__':
    run_calibration_test()