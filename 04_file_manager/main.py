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


