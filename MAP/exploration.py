from path_planner import UNKNOWN, FREE
import numpy as np


def find_closest_frontier(robot_map, start_grid):
    """Finds the closest 'FREE' cell that is adjacent to an 'UNKNOWN' cell."""
    start_r, start_c = start_grid
    free_cells = np.argwhere(robot_map.grid == FREE)
    if free_cells.size == 0: return None

    neighbors = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    closest_frontier = None
    min_dist_sq = float('inf')

    for (r, c) in free_cells:
        is_frontier = False
        for dr, dc in neighbors:
            nr, nc = r + dr, c + dc
            if 0 <= nr < robot_map.height and 0 <= nc < robot_map.width:
                if robot_map.grid[nr, nc] == UNKNOWN:
                    is_frontier = True;
                    break

        if is_frontier:
            dist_sq = (r - start_r) ** 2 + (c - start_c) ** 2
            if dist_sq < min_dist_sq:
                min_dist_sq = dist_sq
                closest_frontier = (r, c)

    if closest_frontier:
        print(f"   -> Found closest frontier at {closest_frontier}.")
    else:
        print("   -> No reachable frontiers found.")

    return closest_frontier