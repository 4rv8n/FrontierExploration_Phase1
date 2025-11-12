import time, board, adafruit_bno055, json, os
CALIBRATION_FILE = 'bno055_calibration.json'
bno = None
def setup_bno(load_calibration=False):
    global bno
    try:
        i2c = board.I2C()
        bno = adafruit_bno055.BNO055_I2C(i2c)
        print("   - BNO055 Initialized.")
        if load_calibration: load_calibration_data()
    except Exception as e:
        print(f"   - [FATAL ERROR] BNO055 not found. Check wiring. Error: {e}")
        bno = None
def save_calibration_data():
    if bno is None or not bno.calibrated: return False
    try:
        cal_data = bno.offsets
        with open(CALIBRATION_FILE, 'w') as f: json.dump(cal_data, f)
        print(f"\n✅ BNO055 Calibration saved.")
        return True
    except Exception as e: return False
def load_calibration_data():
    global bno
    if bno is None: return False
    if not os.path.exists(CALIBRATION_FILE): return False
    try:
        with open(CALIBRATION_FILE, 'r') as f: cal_data = json.load(f)
        bno.offsets = cal_data
        print(f"✅ BNO055 Calibration loaded.")
        time.sleep(0.5); return True
    except Exception as e: return False
def get_robot_heading():
    if bno:
        try:
            heading = bno.euler[0]
            if heading is not None: return heading
        except Exception: pass
    return 0.0