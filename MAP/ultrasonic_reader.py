import RPi.GPIO as GPIO
import time
from statistics import median
from config import TRIG_L, ECHO_L, TRIG_R, ECHO_R, TRIG_B, ECHO_B

MAX_READING_CM = 400
PINS = {}  # Dictionary to hold all pin pairs


def setup_ultrasonic_sensors():
    global PINS
    PINS = {
        'left': (TRIG_L, ECHO_L),
        'right': (TRIG_R, ECHO_R),
        'back': (TRIG_B, ECHO_B)
    }
    for name, (trig, echo) in PINS.items():
        GPIO.setup(trig, GPIO.OUT)
        GPIO.setup(echo, GPIO.IN)
        GPIO.output(trig, False)
    print("   - HC-SR04 (x3) Initialized.")
    time.sleep(0.5)


def _get_distance_raw(trig_pin, echo_pin):
    """Internal function to read from a single sensor pin pair."""
    GPIO.output(trig_pin, True)
    time.sleep(0.00001);
    GPIO.output(trig_pin, False)

    start_time, stop_time, timeout_start = time.time(), time.time(), time.time()

    while GPIO.input(echo_pin) == 0:
        start_time = time.time()
        if start_time - timeout_start > 0.1: return MAX_READING_CM

    while GPIO.input(echo_pin) == 1:
        stop_time = time.time()
        if stop_time - start_time > 0.1: return MAX_READING_CM

    time_elapsed = stop_time - start_time
    distance = (time_elapsed * 34300.0) / 2.0

    return distance if distance > 2 else MAX_READING_CM


def get_distance_left():
    return _get_distance_raw(PINS['left'][0], PINS['left'][1])


def get_distance_right():
    return _get_distance_raw(PINS['right'][0], PINS['right'][1])


def get_distance_back():
    return _get_distance_raw(PINS['back'][0], PINS['back'][1])