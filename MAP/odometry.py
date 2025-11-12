import time, math
from motor_control import MotorController
from config import TRACK_WIDTH_CM
from imu_reader import get_robot_heading
class OdometryTracker:
    def __init__(self, initial_x=0.0, initial_y=0.0, initial_theta_deg=0.0):
        self.x, self.y = initial_x, initial_y
        self.theta_rad = math.radians(initial_theta_deg)
        self.last_time = time.time()
        self.motor_controller = MotorController()
        print("   - Odometry Tracker Initialized.")
    def update_pose(self):
        current_time = time.time(); dt = current_time - self.last_time
        if dt == 0: dt = 0.001
        self.last_time = current_time
        v_left, v_right = self.motor_controller.get_current_speeds()
        v = (v_right + v_left) / 2.0
        self.x += v * math.cos(self.theta_rad) * dt
        self.y += v * math.sin(self.theta_rad) * dt
        self.theta_rad = math.radians(get_robot_heading())
        return self.get_pose()
    def get_pose(self): return self.x, self.y, math.degrees(self.theta_rad)
    def cleanup(self): self.motor_controller.cleanup()