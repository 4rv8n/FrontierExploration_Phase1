import RPi.GPIO as GPIO
import time
from config import *
from odometry import OdometryTracker
from path_planner import GridMap, a_star_search, FREE, OCCUPIED, UNKNOWN
from mapping import setup_servo, cleanup_servo, update_map_with_scan
from imu_reader import setup_bno
from path_follower import follow_path
from exploration import find_closest_frontier
from ultrasonic_reader import setup_ultrasonic_sensors
from lidar_reader import setup_tfluna, ser as lidar_ser

MAP_FILENAME = "exploration_map.pkl"  # The map will be saved here


def main():
    odom_tracker = None
    try:
        # --- 1. INITIALIZATION ---
        print("🤖 Phase 1 (Exploration): Initializing Robot Systems...")
        GPIO.setmode(GPIO.BOARD) #if GPIO Physical

        #GPIO.setmode(GPIO.BCM) if GPIO MODE
        # Setup all sensors
        setup_bno(load_calibration=True)
        setup_servo(SERVO_PIN)
        setup_ultrasonic_sensors()
        if not setup_tfluna(): return  # Exit if LiDAR fails

        # Setup Odometry (which initializes motors)
        odom_tracker = OdometryTracker(initial_x=INITIAL_ROBOT_X_CM,
                                       initial_y=INITIAL_ROBOT_Y_CM)
        DOCK_GRID = (int(INITIAL_ROBOT_Y_CM / GRID_RESOLUTION_CM),
                     int(INITIAL_ROBOT_X_CM / GRID_RESOLUTION_CM))

        # Load map if it exists, otherwise create a new one
        robot_map = GridMap.load_map(MAP_FILENAME)
        if robot_map is None:
            robot_map = GridMap(GRID_WIDTH_CELLS, GRID_HEIGHT_CELLS, GRID_RESOLUTION_CM)

        print("\nPlace robot at starting dock. Press Enter to begin exploration...")
        input()

        # --- 2. MAIN EXPLORATION LOOP (Scan -> Find Frontier -> Move -> Repeat) ---
        while True:
            # 1. SCAN: Robot stops and sweeps 180-degrees
            update_map_with_scan(robot_map, odom_tracker)

            # 2. LOCATE: Get current position
            start_x, start_y, _ = odom_tracker.get_pose()
            start_grid = robot_map.coord_to_grid(start_x, start_y)
            if start_grid[0] is None:
                print("Robot is off-map! Stopping.");
                break

            # 3. FIND FRONTIER: Find the nearest "open space"
            target_grid = find_closest_frontier(robot_map, start_grid)

            if target_grid is None:
                print("✅ Exploration complete! No frontiers left.")
                break  # Exit the main loop to go to docking

            # 4. PLAN: Find a path to the frontier
            path = a_star_search(robot_map, start_grid, target_grid)

            if path:
                # 5. MOVE: Follow the path (with 360-degree avoidance)
                print(f"   -> Moving to frontier at {target_grid}...")
                path_success = follow_path(odom_tracker, path, robot_map, GRID_RESOLUTION_CM)
                if not path_success:
                    print("   -> Path blocked. Re-scanning from new location.")
                    # Loop will restart and re-scan
            else:
                # No path to the closest frontier, mark it as blocked
                robot_map.set_cell(target_grid[0], target_grid[1], OCCUPIED)
                print(f"   -> No path to frontier {target_grid}. Marking as blocked.")

        # --- 3. RETURN TO DOCK ---
        print("\n🏠 Exploration complete. Returning to dock...")
        start_x, start_y, _ = odom_tracker.get_pose()
        start_grid = robot_map.coord_to_grid(start_x, start_y)
        return_path = a_star_search(robot_map, start_grid, DOCK_GRID)

        if return_path:
            print("   -> Following path back to dock.")
            follow_path(odom_tracker, return_path, robot_map, GRID_RESOLUTION_CM)

        print("At dock. Mission complete.")
        robot_map.save_map(MAP_FILENAME)  # Auto-save the final map

    except KeyboardInterrupt:
        print("\nMission interrupted by user.")
        if 'robot_map' in locals() and robot_map is not None:
            print("Emergency saving map...")
            robot_map.save_map("emergency_save.pkl")
    finally:
        # --- 4. SYSTEM CLEANUP ---
        print("\n🧼 Cleaning up GPIO...")
        if odom_tracker: odom_tracker.cleanup()
        cleanup_servo()
        if lidar_ser and lidar_ser.is_open: lidar_ser.close()
        GPIO.cleanup()


if __name__ == '__main__':
    main()