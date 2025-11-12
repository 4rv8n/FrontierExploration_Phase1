import serial, time, struct
SERIAL_PORT = '/dev/ttyS0'; BAUD_RATE = 115200
ser = None
def setup_tfluna():
    global ser
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"   - TF LUNA Initialized on {SERIAL_PORT}.")
        return True
    except Exception as e:
        print(f"   - [FATAL ERROR] Could not open {SERIAL_PORT}. Error: {e}"); return False
def get_distance_tfluna():
    if ser is None or not ser.is_open: return 999.0 # Return large value on fail
    try:
        if ser.in_waiting > 0:
            if ser.read(1) == b'\x59':
                if ser.read(1) == b'\x59':
                    data = ser.read(7)
                    distance_mm = struct.unpack('<H', data[0:2])[0]
                    return distance_mm / 10.0 # Convert mm to cm
        time.sleep(0.001)
        return 999.0 # Return large value if no new data
    except Exception as e: return 999.0