from pathlib import Path
from datetime import datetime

# Get the current working directory
current_directory = Path.cwd()

print("======================")
print("STARK LAB File Manager")
print("======================")

print(f"\nCurrent Directory: {current_directory}")
print("======================")

'''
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
print("======================")

# File metadata
print("\nFile Information:")

for item in current_directory.iterdir():
    if item.is_file():
        file_info = item.stat()
        modified = datetime.fromtimestamp(file_info.st_mtime)
        file_size = file_info.st_size
        print(f"\nFile: {item.name}")
        print(f"File Type: {item.suffix}")
        print(f"Size: {file_size} bytes")
        print(f"Size: {file_size / 1024:.2f} KiB")
        print(f"Size: {file_size / (1024**2):.2f} MiB")
        print(f"Last Modified: {modified.strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"Last Modified in days: {(datetime.now() - modified).days}")
print("======================")

# Files sorting by size from largest to smallest, and print the top 5 largest files with their size in KiB
files = [item for item in current_directory.iterdir() if item.is_file()]
sorted_files = sorted(files, key=lambda item: item.stat().st_size, reverse=True)
print("\nTop 5 Largest Files:")
for item in sorted_files[:5]:
    file_info = item.stat()
    print(f"{item.name}: {file_info.st_size / 1024:.2f} KiB")
print("======================")

# Search for a specific file by extension and print the results
search_extension = '.' + input("\nEnter the file extension to search for (e.g., .txt, .py): ").strip().lstrip(".").lower()
files_ex = [item for item in current_directory.iterdir() if item.is_file() and item.suffix.lower() == search_extension]
item_count = 0
for item in files_ex:
    print(f"[FILE] {item.name}")
    item_count += 1
if not files_ex:
    print(f"No files found with the extension '{search_extension}'")
print(f"\nTotal files in Current Directory: {item_count}")
print("======================")

# Search for a specific file by name and print the results and the total number of files found
search_name = input("\nEnter the file name to search for (e.g., test.py): ").strip().lower()
searching_name = [item for item in current_directory.rglob("*") if item.is_file() and search_name in item.name.lower()]
sorted_files = sorted(searching_name, key=lambda item: item.stat().st_size, reverse=True)
print(f"\nThis is the first {min(5, len(sorted_files))} results of your search:")

for item in sorted_files[:5]:
    file_info = item.stat()
    file_size = file_info.st_size
    print(f"[FILE] {item.name} - {file_size / 1024:.2f} KiB and is located in {item}")
if not searching_name:
    print(f"No files found with the name '{search_name}'")
item_count = len(searching_name)
print(f"\nTotal files in Current Directory: {item_count}")
print("======================")

# Folder Creator v1.0

print("\nFolder Creator")
folder_name = input("\nEnter the name of the new folder: ").strip()
new_folder = current_directory / folder_name

def check_folder():
    if not folder_name:
        print("Folder name cannot be empty.")
        return False
    if new_folder.exists() and new_folder.is_dir():
        print(f"The folder '{folder_name}' already exists.")
        return False

    if new_folder.exists() and new_folder.is_file():
        print(f"A file with the name '{folder_name}' already exists.")
        return False

    print(f"The folder '{folder_name}' does not exist and will be created.")
    return True

can_create = check_folder()
if can_create:
    new_folder.mkdir()
    print(f"The folder '{folder_name}' has been created in {new_folder.resolve()}.")

print("======================")


# Folder(s) Creator v2.0

print("\nFolder(s) Creator v2.0")
project_name = input("\nEnter the name of the new project: ").strip()
def check_project():
    if not project_name:
        print("Project name cannot be empty.")
        return False
    else:
        print(f"The project '{project_name}' will be created.")
        return True

def create_project_structure(project_name):
    base_path = current_directory / "04_file_manager" / "Projects" / project_name
    folders_to_create = [
        base_path,
        base_path / "Source",
        base_path / "Documentation",
        base_path / "Backup"
    ]
    for folder in folders_to_create:
        if folder.is_dir():
            print(f"Already exists: {folder.resolve()}")
        elif folder.is_file():
            print(f"A file with the name '{folder.name}' already exists at {folder.resolve()}. Cannot create folder.")
        else:
            folder.mkdir(parents=True, exist_ok=True)
            print(f"Created: {folder.resolve()}")
name = check_project()
if name:
    create_project_structure(project_name)
    print(f"\nProject structure for '{project_name}' has been created.")
    print("\n[DIR] Projects")
    print(f"├── [DIR] {project_name}")
    print(f"│   ├── [DIR] Source")
    print(f"│   ├── [DIR] Documentation")
    print(f"│   └── [DIR] Backup")

else:
    print("Project creation aborted due to invalid project name.")
print("======================")


# File Renamer v1.0

# working on test_files directory
print("\nFile Renamer v1.0")
path = current_directory / "04_file_manager" / "test_files"
print(f"\nWorking on files with suffix '.txt' in the directory:\n {path.resolve()}")
print("\nFiles and folders in the directory:")

def list_files_and_folders(directory):
    for item in directory.rglob('*'):
        if item.is_dir():
            print(f"[FOLDER] {item.name}")
            print(f"Path: {item.resolve()}")
        else:
            print(f"[FILE] {item.name}")
            print(f"Path: {item.resolve()}")
    print("======================")

def rename_file(old_name, new_name):
    # Check if the name contain whitespace or is empty
    if not old_name.strip() or not new_name.strip():
        print("File names cannot be empty.")
        return
    # Check if the old file does not exist or is not a file
    old_path = path / old_name
    if not old_path.is_file():
        print(f"File '{old_name}' does not exist or is not a file.")
        return
    # Check if the new file name already exists
    new_path = path / new_name
    if new_path.exists():
        print(f"File '{new_name}' already exists in {path.resolve()}.")
        return

    # Rename the file
    old_path.rename(new_path)
    print(f"File renamed from '{old_name}' to '{new_name}' in {path.resolve()}.")

list_files_and_folders(path)
old_name = input("\nEnter the current name of the file to rename (with extension): ").strip()
new_name = input("Enter the new name for the file (with extension): ").strip()
rename_file(old_name, new_name)
list_files_and_folders(path)

# File Mover v1.0
path = current_directory / "04_file_manager" / "test_files"
# moving files from one folder to another folder
def move_file(file_name, destination_folder):
    source = path / file_name
    destination_folder_path = path / destination_folder
    if not source.is_file():
        print(f"File '{file_name}' does not exist or is not a file.")
        return False
    if not destination_folder_path.is_dir():
        print(f"Destination folder '{destination_folder}' does not exist or is not a directory.")
        return False
    if (destination_folder_path / file_name).exists():
        print(f"File '{file_name}' already exists in the destination folder '{destination_folder}'.")
        return False

    source.rename(destination_folder_path / file_name)
    print(f"File '{file_name}' has been moved to '{destination_folder}'.")
    return True

file_name = input("\nEnter the name of the file to move (with extension): ").strip()
destination_folder = input("Enter the name of the destination folder: ").strip()
move_file(file_name, destination_folder)
'''
# File Deleter v1.0
path = current_directory / "04_file_manager" / "test_files"

def delete_file(file_name):
    file_path = path / file_name
    if not file_path.is_file():
        print(f"File '{file_name}' does not exist or is not a file.")
        return False
    confirmation = input(f"Are you sure you want to delete '{file_name}'? (yes/no): ").strip().lower()
    if confirmation == 'yes':
        file_path.unlink()
        print(f"File '{file_name}' has been deleted.")
        return True
    else:
        print("File deletion canceled.")
        return False

file_name = input("\nEnter the name of the file to delete (with extension): ").strip()
delete_file(file_name)
