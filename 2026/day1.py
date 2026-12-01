import os
import lib

if __name__ == "__main__":
    folder_name = "2026\\example_files"
    file_name = "day1_ex.txt"
    current_dir = os.getcwd()

    # Import file
    file = open(os.path.join(current_dir, folder_name, file_name), 'r')
    data = lib.import_data(folder_name, file_name)
    a=1