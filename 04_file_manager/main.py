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
print("======================")

# List all files and directories in the current directory, full path
for item in current_directory.iterdir():
    if item.is_dir():
        print(f"[FOLDER] {item}")
    else:
        print(f"[FILE] {item}")
print("======================")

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
print("======================")

# List only files with .py extension and how many of them are there
py_file_count = 0
for item in current_directory.iterdir():
    if item.is_file() and item.suffix == ".py":
        print(f"[Python File] {item.name}")
        py_file_count += 1

print(f"\nPython Files: {py_file_count}")
print("======================")

# List of all files, directories and files with .py extension in the current directory
print("\nAll Files and Directories:")
print(f"Folders: {folder_count}")
print(f"Files: {file_count}")
print(f"Python Files: {py_file_count}")
print(f"Total Items: {folder_count + file_count + py_file_count}")
print("======================")

# Empty folders managment
item_count = 0
if not any(current_directory.iterdir()):  # Check if the folder is empty
    print("The current directory is empty.")
else:
    item_count = len(list(current_directory.iterdir()))

for item in current_directory.iterdir():
    if item.is_dir() and not any(item.iterdir()):
        print(f"[EMPTY FOLDER] {item.name}")
        
print(f"\nTotal Items in Current Directory: {item_count}")