import os
import lib

def fold_code(code, split_point):
    first_half = code[:split_point]
    second_half = code[split_point:]
    folded_code = ''
    for i, color in enumerate(first_half):
        if i <= len(second_half) - 1:
            if color == '?' or color == second_half[i]:
                folded_code += second_half[i]
            elif second_half[i] == '?':
                folded_code += second_half[i]
            else:
                return code
        else:
            folded_code += color
    return folded_code


def part1(data):
    total_instructions = 0
    folded_code_list = []

    for code in data:
        for split_point in range(len(code) // 2 + len(code) % 2, len(code)):
            code_tail = code[split_point:]
            folded_code = fold_code(code, split_point)
            if folded_code != code:
                while folded_code[:len(folded_code)//2] == folded_code[len(folded_code)//2:]:
                    folded_code = folded_code[:len(folded_code)//2]
                break
            # If failed, move split point and try again
        folded_code_list.append(folded_code)
        total_instructions += len(folded_code)


    return total_instructions

if __name__ == "__main__":
    folder_name = "2026\\example_files"
    file_name = "day4_ex.txt"
    current_dir = os.getcwd()

    # Import file
    file = open(os.path.join(current_dir, folder_name, file_name), 'r')
    data = lib.import_data(folder_name, file_name)
    res1 = part1(data)
    print(f'Result part 1: {res1}')