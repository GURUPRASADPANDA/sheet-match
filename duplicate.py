import os
import hashlib
from collections import defaultdict

def find_duplicate_files(folder_path):
    """
    Scans a folder and finds all duplicate files based on their content.

    Args:
        folder_path (str): The full path to the folder to scan.
    """
    # --- 1. Input Validation ---
    if not os.path.isdir(folder_path):
        print(f"Error: The folder was not found at '{folder_path}'")
        return

    print(f"Scanning folder for duplicates: {folder_path}\n")

    # Use a dictionary to store file hashes.
    # The key will be the file's hash, and the value will be a list of file paths
    # that have that hash. defaultdict makes it easier to append to lists.
    hashes = defaultdict(list)
    duplicates = []

    # --- 2. Iterate Through Files and Calculate Hashes ---
    # os.walk is great for going through all files, even in subdirectories.
    for dirpath, _, filenames in os.walk(folder_path):
        for filename in filenames:
            # Construct the full path to the file.
            file_path = os.path.join(dirpath, filename)
            
            try:
                # Calculate the file's hash. We read the file in binary mode ('rb').
                with open(file_path, 'rb') as f:
                    # Read the file in chunks to handle large files efficiently.
                    file_hash = hashlib.md5()
                    while chunk := f.read(8192):
                        file_hash.update(chunk)
                
                # Get the hexadecimal representation of the hash.
                current_hash = file_hash.hexdigest()
                
                # Add the file path to our dictionary under its hash.
                hashes[current_hash].append(file_path)

            except (IOError, OSError) as e:
                print(f"Could not read file: {file_path} - Error: {e}")
            except Exception as e:
                print(f"An unexpected error occurred with file {file_path}: {e}")

    # --- 3. Identify and Report Duplicates ---
    # Now, go through the dictionary and find any hashes that have more than one file path.
    for file_list in hashes.values():
        if len(file_list) > 1:
            duplicates.append(file_list)

    # --- 4. Print the Results ---
    print("--- Scan Complete ---")
    if not duplicates:
        print("No duplicate files found.")
    else:
        print(f"Found {len(duplicates)} sets of duplicate files:\n")
        for i, duplicate_set in enumerate(duplicates, 1):
            print(f"Duplicate Set {i}:")
            for file_path in duplicate_set:
                print(f" - {file_path}")
            print("-" * 20) # Separator for clarity

# --- HOW TO USE ---
if __name__ == "__main__":
    # 1. SET THE FOLDER PATH YOU WANT TO SCAN
    # I've used the same folder from your previous script.
    # For Windows, use 'raw' strings (r"...") to handle backslashes correctly.
    FOLDER_TO_SCAN = r"D:\excel match\Community Members"

    # 2. RUN THE FUNCTION
    # You don't need to change anything below this line.
    find_duplicate_files(FOLDER_TO_SCAN)
