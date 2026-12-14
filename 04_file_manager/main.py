from pathlib import Path

# Get the current working directory
current_directory = Path.cwd()

print("STARK LAB File Manager")
print("======================")

print(f"Current Directory: {current_directory}")

# List all files and directories in the current directory
for item in current_directory.iterdir():
    if item.is_dir():
        print(f"[FOLDER] {item.name}")
    else:
        print(f"[FILE] {item.name}")

# List all files and directories in the current directory, full path
for item in current_directory.iterdir():
    if item.is_dir():
        print(f"[FOLDER] {item}")
    else:
        print(f"[FILE] {item}")

# Folders and files count
folder_count = 0
file_count = 0

for item in current_directory.iterdir():
    if item.is_dir():
        folder_count += 1
    else:
        file_count += 1

print(f"\nFolders: {folder_count}")
print(f"Files: {file_count}")

# List only files with .py extension
