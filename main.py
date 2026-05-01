# Point it at a messy folder (Ex: Downloads) and it will organize files into subfolders based on file type
# Apr 28, 2026
# Joshua Lopez
# Test

import os
import shutil
import sys

def get_directory() -> str:
    directory = input("Enter directory path: ")
    return directory

def categorize_file_types(directory: str) -> list:
    # Iterates through the folder to get all file types and returns type categories in list format

    type_list = []
    
    for e in os.scandir(directory):
        if e.is_file():
            file_extension = os.path.splitext(e)[1]
            if file_extension.lower() in (".png", ".jpg", ".jpeg", ".gif") and "Images" not in type_list:
                type_list.append("Images")
            elif file_extension.lower() in (".mp4") and "Videos" not in type_list:
                type_list.append("Videos")
            elif file_extension.lower() in (".pdf", ".docx", ".ppt") and "Documents" not in type_list:
                type_list.append("Documents")
            elif file_extension.lower() in (".zip", ".7z") and "Archives" not in type_list:
                type_list.append("Archives")
            elif "Misc" not in type_list:
                type_list.append("Misc")
    
    return type_list

def move_files_to_folders(directory: str, cat_list: list, dry_run=False):
    # Iterates through the folder and sorts each file into it's corresponding category folder.

    if len(sys.argv) > 1 and sys.argv[1] == "dry": dry_run = True

    for e in os.scandir(directory):
        if e.is_file():
            file_extension = os.path.splitext(e)[1]
            if file_extension.lower() in (".png", ".jpg", ".jpeg", ".gif") and "Images" in cat_list:
                dest = directory + "/Images/"
                if dry_run:
                    print(f"[DRY RUN] Move {e.path} -> {dest}")
                else:
                    shutil.move(e.path, dest)

            elif file_extension.lower() in (".mp4") and "Videos" in cat_list:
                dest = directory + "/Videos/"
                if dry_run:
                    print(f"[DRY RUN] Move {e.path} -> {dest}")
                else:
                    shutil.move(e.path, dest)

            elif file_extension.lower() in (".pdf", ".docx", ".ppt") and "Documents" in cat_list:
                dest = directory + "/Documents/"
                if dry_run:
                    print(f"[DRY RUN] Move {e.path} -> {dest}")
                else:
                    shutil.move(e.path, dest)

            elif file_extension.lower() in (".zip", ".7z") and "Archives" in cat_list:
                dest = directory + "/Archives/"
                if dry_run:
                    print(f"[DRY RUN] Move {e.path} -> {dest}")
                else:
                    shutil.move(e.path, dest)

            elif "Misc" in cat_list: 
                dest = directory + "/Misc/"
                if dry_run:
                    print(f"[DRY RUN] Move {e.path} -> {dest}")
                else:
                    shutil.move(e.path, dest)





if __name__ == "__main__":
    # Back up into the user directory as a starting point (NOT "USERS")
    os.chdir("../../../")

    # Get the new directory and move into it
    path = get_directory()
    os.chdir(path)

    # Categories created
    category_list = categorize_file_types(os.getcwd())

    # Create the folders for corresponding categories
    for cat in category_list:
        if len(sys.argv) > 1 and sys.argv[1] == "dry":
            print(f"[DRY RUN] Make directory {cat}")
        else:
            os.mkdir(cat)
    
    # Move files into folders
    move_files_to_folders(os.getcwd(), category_list)
    


