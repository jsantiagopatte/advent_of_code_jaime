import os
import lib

def part1(data):

    freq_dict = {}
    for id in data:
        if int(id) not in freq_dict:
            freq_dict[int(id)] = 1
        else:
            freq_dict[int(id)] += 1

    sorted_ids = sorted(freq_dict.items(), key = lambda item: item[1], reverse = True)
    result_1 = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]
    result_2 = sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0]

    return [result_1, result_2]


if __name__ == "__main__":
    folder_name = "2026\\input_files"
    file_name = "day1.txt"
    current_dir = os.getcwd()

    # Import file
    file = open(os.path.join(current_dir, folder_name, file_name), 'r')
    data = lib.import_data(folder_name, file_name)
    [result_1, result_2] = part1(data)
    print(f'Answer part 1: {result_1}')
    print(f'Answer part 2: {result_2}')