import pickle
import matplotlib.pyplot as plt
import numpy as np
from path_planner import GridMap, UNKNOWN, FREE, OCCUPIED, GOAL

MAP_FILE_TO_VIEW = "exploration_map.pkl"


def visualize_map(grid_map_object):
    data = grid_map_object.grid
    cmap = plt.cm.colors.ListedColormap(['gray', 'white', 'black', 'green'])
    bounds = [-1.5, -0.5, 0.5, 1.5, 2.5]
    norm = plt.cm.colors.BoundaryNorm(bounds, cmap.N)
    plt.figure(figsize=(10, 10))
    plt.imshow(data, cmap=cmap, norm=norm, origin='lower')
    plt.title(f"Saved Map: {MAP_FILE_TO_VIEW}")
    plt.xlabel(f"Grid Columns (X-axis, {grid_map_object.resolution} cm/cell)")
    plt.ylabel(f"Grid Rows (Y-axis, {grid_map_object.resolution} cm/cell)")
    cbar = plt.colorbar(ticks=[-1, 0, 1, 2])
    cbar.set_ticklabels(['Unknown', 'Free', 'Occupied', 'Goal'])
    plt.grid(True, color='silver', linestyle='--', linewidth=0.5)
    plt.show()


if __name__ == '__main__':
    print(f"Attempting to load and view map: {MAP_FILE_TO_VIEW}")
    saved_map = GridMap.load_map(MAP_FILE_TO_VIEW)

    if saved_map:
        print("Map loaded successfully. Opening visualization...")
        visualize_map(saved_map)

    else:
        print(f"Could not load map. Did you run main_explore.py to create '{MAP_FILE_TO_VIEW}'?")