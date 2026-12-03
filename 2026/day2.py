import os
import lib

def parse_program_stats(program):
    # Parse the program into a dict
    program_dict = {'r': 0,
                    'o': 0,
                    'y': 0,
                    'g': 0,
                    'b': 0,
                    'v': 0}
    
    for letter in program:
        program_dict[letter] += 1        

    return program_dict

def check_program_status(program_dict):
    program_run = False
    for letter in program_dict:
        if program_dict[letter] > 0:
            program_run = True
    return program_run

def part2(data):

    program = data [0]
    path_str = 'roygbv'
    pos_str = 'r'
    distance = 0

    # Pre-parse program for program stats
    program_stats = parse_program_stats(program)
    
    # Outer loop through the program
    run_program = True
    while run_program:
        pos_int = path_str.index(pos_str)
        # Create relative string for current position
        rel_str = path_str[pos_int:] + path_str[:pos_int]
        prov_delta = len(path_str)
        # Inner loop
        search = True
        search_idx = 0
        while search:
            char_search = rel_str[search_idx]
            if program_stats[char_search] > 0:
                delta = prov_delta
                program_stats[char_search] = program_stats[char_search] - 1
                search = False
            else:
                search_idx += 1
                prov_delta -= 1
        pos_str = char_search
        distance = distance + delta
        run_program = check_program_status(program_stats)

    sol2 = distance
    return sol2

def part1(data):

    # Boundary conds
    path_str = 'roygbv'
    start_pos = 'r'
    
    # Initialize
    program = data[0]
    pos_str = start_pos
    distance = 0
    
    for instruct_str in program:
        pos_int = path_str.index(pos_str)
        instruct_int = path_str.index(instruct_str)
        if instruct_int > pos_int:
            delta = instruct_int - pos_int
        elif instruct_int <= pos_int:
            delta = len(path_str) - pos_int + instruct_int

        distance = distance + delta
        pos_str = instruct_str
    
    sol1 = distance
    return sol1


if __name__ == "__main__":
    folder_name = "2026\\input_files"
    file_name = "day2.txt"
    current_dir = os.getcwd()

    # Import file
    file = open(os.path.join(current_dir, folder_name, file_name), 'r')
    data = lib.import_data(folder_name, file_name)

    sol1 = part1(data)
    sol2 = part2(data)
    print(f'Solution part 1: {sol1}')
    print(f'Solution part 2: {sol2}')