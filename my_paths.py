#Python file handling
# A file is a place on your computer where data is stored
# A path is simply the address of a file or folder on your computer, just like a home address tells you where somenone lives.

#1. Current working Directory (CWD)
# Using os.getcwd() to get working directory

import os
from pathlib import Path
# Get the current working directory

print("Current working directory:", os.getcwd())



#2. Absolute vs. Relative Paths
#Absolute path example
absolute_path = r"c:\Users\userrrr\Desktop\paths"

# Relative path example
relative_path = "my_paths.py"

print('Absolute Path:', absolute_path)
print("Relative Path:", relative_path)



#3. Joining Paths (The right way)

folder = "c:/Users/userrrr/Desktop/paths"
filename = "my_paths.py"

path = os.path.join(folder, filename)
print("Full path:", path)



#4. Checking if a file or folder exists

path = "my_paths.py"

if os.path.exists(path):
    print("Yes, the file exists!")
else:
    print("file not found.")



#5. Using pathlib (Modern way)

# Current working directory
print("Current directory:", Path.cwd())

# Create a path object
file = Path("my_paths.py")

# Check if it exits
print("File exists:", file.exists())

# Combine paths
folder = Path("C:/users/userrrr/Desktop")
full_path = folder / "my_paths.py"
print("Full path:", full_path)



#6. Navigating Folders with pathlib

# Get parent folder of current file
print("Parent folder:", Path.cwd().parent)

# List all files in a directory
for file in Path.cwd().iterdir():
    print(file)