import os
import lib
from lib import map_grid
import numpy as np

def get_square(map, top_left, radius, drop):
    i_start = top_left[0]
    j_start = top_left[1]
    top_right = [i_start + drop, j_start + radius]
    bot_right = [top_right[0] + radius, top_right[1] - drop]
    bot_left = [bot_right[0] - drop, bot_right[1] - radius]
    square_coords = [top_left, top_right, bot_right, bot_left]
    square_vals = ['', '', '', '']
    for corner, coord in enumerate(square_coords):
        if map.check_valid_coord(coord[0], coord[1]):
            square_vals[corner] = map.grid[coord[0]][coord[1]]
        else:
            square_vals[corner] = 'x'

    return square_vals

def check_square(square):
    square_valid = True
    for corner in square:
        if corner != '#':
            square_valid = False

    return square_valid

def part1(data):
    squares = 0
    forest_map_raw = map_grid(data)
    forest_map = map_grid(data).grid
    width_forest = len(forest_map[0])
    depth_forest = len(forest_map)

    for i, row in enumerate(forest_map):
        for j, col in enumerate(row):
            max_size = min(width_forest - j, depth_forest - i)
            for j_rel, neighbor in enumerate(row[j+1:j+max_size]): 
                j_check = j_rel + j + 1
                if neighbor == '#':
                    # Calculate corners indexes
                    top_left = [i, j]
                    top_left_map = forest_map[top_left[0]][top_left[1]]
                    top_right = [i, j_check]
                    top_right_map = forest_map[top_right[0]][top_right[1]]
                    bot_left = [i + (j_check-j), j]
                    bot_left_map = forest_map[bot_left[0]][bot_left[1]]
                    bot_right = [i + (j_check-j), j_check]
                    bot_right_map = forest_map[bot_right[0]][bot_right[1]]
                    square_map = [top_left_map, top_right_map, bot_left_map, bot_right_map]
                    # Check the content of corners
                    if  square_map== ['#', '#', '#', '#']:
                        squares += 1
    
    res1 = squares

    return res1

def part2(data):
    squares_total = 0
    forest_map = map_grid(data)
    width_forest = len(forest_map.grid[0])
    depth_forest = len(forest_map.grid)
    for i, row in enumerate(forest_map.grid):
        print(f'Row {i} of {depth_forest}')
        for j, col in enumerate(row): # Outer loop to traverse top corners
            for radius in range(1, width_forest+1): # Inner loop that checks all roations with top corner as center
                for drop in range(0, width_forest+1):
                    square = get_square(forest_map, [i,j], radius, drop)
                    if check_square(square):
                        squares_total += 1

    return squares_total


if __name__ == "__main__":
    folder_name = "2026/input_files"
    file_name = "day3.txt"
    current_dir = os.getcwd()

    # Import file
    file = open(os.path.join(current_dir, folder_name, file_name), 'r')
    data = lib.import_data(folder_name, file_name)
    #res1 = part1(data)
    res2 = part2(data)

    #print(f'Solution part 1: {res1}')
    print(f'Solution part 2: {res2}')