import os
import pandas as pd
import re

def clean_name(name):
    """
    Cleans a name string by:
    1. Replacing multiple whitespace characters with a single space.
    2. Removing leading/trailing whitespace.
    3. Converting to lowercase.
    """
    # Ensure the input is treated as a string
    name_str = str(name)
    # Replace one or more whitespace characters (\s+) with a single space
    standardized_spacing = re.sub(r'\s+', ' ', name_str)
    # Strip leading/trailing spaces and convert to lowercase
    return standardized_spacing.strip().lower()


def find_extra_certificates(excel_file_path, certificates_folder_path, name_column_in_excel):
    """
    Compares names from an Excel sheet with certificate filenames in a folder
    and lists the certificate names that are not in the Excel sheet.

    Args:
        excel_file_path (str): The full path to the .xlsx or .xls Excel file.
        certificates_folder_path (str): The full path to the folder containing the PNG certificates.
        name_column_in_excel (str): The exact name of the column in the Excel file that contains the student names.
    """
    # --- 1. Input Validation ---
    if not os.path.isfile(excel_file_path):
        print(f"Error: The Excel file was not found at '{excel_file_path}'")
        return

    if not os.path.isdir(certificates_folder_path):
        print(f"Error: The certificate folder was not found at '{certificates_folder_path}'")
        return

    print("Starting the verification process...")

    try:
        # --- 2. Read and Clean Names from Excel Sheet ---
        df = pd.read_excel(excel_file_path)

        if name_column_in_excel not in df.columns:
            print(f"Error: The column '{name_column_in_excel}' was not found in the Excel file.")
            print(f"Available columns are: {list(df.columns)}")
            return

        # Apply the cleaning function to each name in the Excel column.
        attendee_names = set(df[name_column_in_excel].apply(clean_name))
        print(f"Successfully read and cleaned {len(attendee_names)} unique names from the Excel sheet.")

        # --- 3. Scan and Clean Certificate Folder Names ---
        all_files_in_folder = os.listdir(certificates_folder_path)

        # Apply the cleaning function to each filename.
        certificate_names = set(
            clean_name(os.path.splitext(f)[0])
            for f in all_files_in_folder if f.lower().endswith('.png')
        )
        print(f"Found and cleaned {len(certificate_names)} PNG certificates in the folder.")

        # --- 4. Compare and Find Differences ---
        extra_certificates = certificate_names - attendee_names

        # --- 5. Report the Results ---
        print("\n--- Verification Complete ---")
        if not extra_certificates:
            print("Success! All certificate names match the names in the Excel sheet.")
        else:
            print(f"Found {len(extra_certificates)} certificates for names NOT listed in the Excel sheet:")
            for name in sorted(list(extra_certificates)):
                print(f" - {name.title()}")

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- HOW TO USE ---
if __name__ == "__main__":
    # 1. SET YOUR FILE AND FOLDER PATHS HERE
    EXCEL_FILE = r"D:\excel match\non_core.xlsx"
    CERTIFICATES_FOLDER = r"D:\excel match\Community Members"

    # 2. SET THE COLUMN NAME FOR STUDENT NAMES
    NAME_COLUMN = "NAME"

    # 3. RUN THE FUNCTION
    find_extra_certificates(EXCEL_FILE, CERTIFICATES_FOLDER, NAME_COLUMN)
