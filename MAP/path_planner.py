import numpy as np
import pickle, heapq, math
from config import GRID_RESOLUTION_CM, GRID_WIDTH_CELLS, GRID_HEIGHT_CELLS

# --- MAP STATES ---
UNKNOWN = -1
FREE = 0
OCCUPIED = 1
# GOAL = 2 # We don't need this for Phase 1

class GridMap:
    def __init__(self, width, height, resolution):
        self.width, self.height, self.resolution = width, height, resolution
        self.grid = np.full((height, width), UNKNOWN, dtype=np.int8)
        print(f"   - GridMap initialized ({width}x{height}) with UNKNOWN state.")
    def coord_to_grid(self, x_cm, y_cm):
        col = int(x_cm / self.resolution); row = int(y_cm / self.resolution)
        if 0 <= row < self.height and 0 <= col < self.width: return row, col
        return None, None
    def set_cell(self, r, c, value):
        if 0 <= r < self.height and 0 <= c < self.width:
            self.grid[r, c] = value
    def save_map(self, filename):
        try:
            with open(filename, 'wb') as f: pickle.dump(self, f)
            print(f"✅ Map successfully saved to {filename}")
        except Exception as e: print(f"❌ Error saving map: {e}")
    @staticmethod
    def load_map(filename):
        try:
            with open(filename, 'rb') as f: loaded_map = pickle.load(f)
            print(f"✅ Map successfully loaded from {filename}"); return loaded_map
        except FileNotFoundError: return None

# --- A* Search Algorithm ---
def heuristic(a, b): return abs(a[0] - b[0]) + abs(a[1] - b[1])
def a_star_search(grid_map, start, goal):
    open_list = [(0, 0, start)]; g_costs = {start: 0}; came_from = {start: None}
    neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    while open_list:
        _, g_cost, current = heapq.heappop(open_list)
        if current == goal:
            path = [];
            while current: path.append(current); current = came_from[current]
            return path[::-1]
        for dr, dc in neighbors:
            neighbor = (current[0] + dr, current[1] + dc); r, c = neighbor
            if not (0 <= r < grid_map.height and 0 <= c < grid_map.width): continue
            # Robot can only path through FREE space
            if grid_map.grid[r, c] != FREE: continue
            new_g_cost = g_cost + 1
            if neighbor not in g_costs or new_g_cost < g_costs[neighbor]:
                g_costs[neighbor] = new_g_cost
                f_cost = new_g_cost + heuristic(neighbor, goal)
                heapq.heappush(open_list, (f_cost, new_g_cost, neighbor))
                came_from[neighbor] = current
    return None