

from pathlib import Path

folder = Path(".././data")

# rglob("*") recursively scans the folder and all subfolders
for file_path in folder.rglob("*"):
    if file_path.is_file():
        print(file_path)          # Full path
        # print(file_path.name)   # Just the filename

