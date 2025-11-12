import RPi.GPIO as GPIO
from config import ENA, ENB, IN1, IN2, IN3, IN4, CALIBRATION_SLOPE, CALIBRATION_OFFSET
PWM_FREQ = 100
def pwm_to_speed(pwm_duty_cycle):
    abs_pwm = abs(pwm_duty_cycle)
    if abs_pwm < 20: return 0.0
    return CALIBRATION_SLOPE * abs_pwm + CALIBRATION_OFFSET
class MotorController:
    def __init__(self):
        for pin in [ENA, IN1, IN2, ENB, IN3, IN4]:
            GPIO.setup(pin, GPIO.OUT)
        self.pwm_left = GPIO.PWM(ENA, PWM_FREQ); self.pwm_right = GPIO.PWM(ENB, PWM_FREQ)
        self.pwm_left.start(0); self.pwm_right.start(0)
        self.current_pwm_left, self.current_pwm_right = 0, 0
        print("   - Motor Controller Initialized.")
    def set_wheel_speeds(self, pwm_left, pwm_right):
        self.current_pwm_left = max(-100, min(100, pwm_left))
        self.current_pwm_right = max(-100, min(100, pwm_right))
        if self.current_pwm_left >= 0:
            GPIO.output(IN1, GPIO.HIGH); GPIO.output(IN2, GPIO.LOW)
            self.pwm_left.ChangeDutyCycle(self.current_pwm_left)
        else:
            GPIO.output(IN1, GPIO.LOW); GPIO.output(IN2, GPIO.HIGH)
            self.pwm_left.ChangeDutyCycle(abs(self.current_pwm_left))
        if self.current_pwm_right >= 0:
            GPIO.output(IN3, GPIO.HIGH); GPIO.output(IN4, GPIO.LOW)
            self.pwm_right.ChangeDutyCycle(self.current_pwm_right)
        else:
            GPIO.output(IN3, GPIO.LOW); GPIO.output(IN4, GPIO.HIGH)
            self.pwm_right.ChangeDutyCycle(abs(self.current_pwm_right))
    def get_current_speeds(self):
        return pwm_to_speed(self.current_pwm_left), pwm_to_speed(self.current_pwm_right)
    def stop(self): self.set_wheel_speeds(0, 0)
    def cleanup(self):
        self.stop(); self.pwm_left.stop(); self.pwm_right.stop()
        print("   - Motor Controller cleanup complete.")