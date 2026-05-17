#1. Setting up
# Its cleaner to workinside a folder so files don't clutter your dektop.
import json
from pathlib import Path

workspace = Path("workspace_files")
workspace.mkdir(exist_ok=True)
file_path = workspace / "notes.txt"
file_path


#2. Create a file
#There are two common ways to "create":
# w (write): Creates the file if it doesn"t exist; overwrites if it does.
# x (exclusive create): creates the file only if it doesn't exist: errors if it does (safer if you don't want to overwrite by mistake).
# Use w when you're okay with replacing old content; use x when you want to avoid accidental overwrites.

# (A) Create or overwrite using 'w'
# f = open(file_path, "w", encoding="utf-8")
# f.write("This is the first line in notes.txt\n")
# f.close()

# (B) Safe-create using 'x' 
# f = open(workspace / "created_once.txt", "x", encoding="utf-8")
# f.write("This file will only be created if it doesn't exist.\n")
# f.close()


#3. Open a file
# Opening a file prepares it for reading or writing.

# Open for writing again (this will overwrite)
# f = open(file_path, "a", encoding="utf-8")
# f.write("Replaced the old content with this line.\n")
# f.close()


#4. Write to a file
# writing puts text into the file. write() does not add newlines automatically (you add \n yourself).
# f = open(file_path, "a", encoding="utf-8")
# f.write("Shopping List:\n")
# f.write(" - Rice\n")
# f.write(" - Beans\n")
# f.write(" - Garri\n")
# f.close()


#5. Append to a file
# Append adds to the end without deleting what's already there.
# f = open(file_path, "a", encoding="utf-8")
# f.write(" - Groundnut oil\n")
# f.write(" - Maggi\n")
# f.close()


#6. Read from a file
# - There are four common ways:
# - read() - whole file as one string
# - read(n)  - first n characters
# - readline()  - one line
# - readlines()  - list of all lines

# Read the whoel file
f = open(file_path, "r", encoding="utf-8")
content = f.read()
f.close()
print(content)

# Read first n characters
f = open(file_path, "r", encoding="utf-8")
print(f.read(39))
f.close()

# Read line-by-line
f = open(file_path, "r", encoding="utf-8")
print("First line:", f.readline().rstrip())
print("Second line:", f.readline().rstrip())
f.close()

# Read as a list of lines
f = open(file_path, "r", encoding="utf-8")
lines = f.readlines()
f.close()
print("Line list:", [line.rstrip() for line in lines])

# Iterate over lines (memory-friendly)
f = open(file_path, "r", encoding="utf-8")
for line in f:
    print("->", line.rstrip())
f.close()


#7. Close the file
# - Always close files opened with open(...).
# - It flushes (saves) any buffered data to disk.
# - It releases the OS handle so other programs can use the file.
# - It avoids weird bugs (especially on Windows).

# You have seen f.close() above. But there’s a better way…


#8. Use with open(...) as f: (best practice)
# The with statement automatically closes the file even if an error happens. This is the recommended way.

# Write safely
# with open(file_path, "w", encoding="utf-8") as f:
#     f.write("My to do list:\n")
#     f.write(" - Revise Python file handling\n")
#     f.write(" - Practice error handling within a function")
#     f.write(" - Practice JSON & CSV\n")

# Append safely
# with open(file_path, "a", encoding="utf-8") as f:
#     f.write(" - Build a small project\n")


# Try to read a file that doesn't exist
try:
    with open(workspace / "missing_file.txt", "r") as f:
        content = f.read()
        print("FIle content:", content)
except FileNotFoundError:
    print("Oops! That file doesn't exist yet.")
    print("Let's create it first!")

    # Now create the file
    with open(workspace / "missing_file.txt", "w") as f:
        f.write("Now I exist!")
    print("File created successfully!")


# Check if our file exists
if file_path.exists():
    print(f"Found the file: {file_path.name}")

    # Get some information about the file
    file_size = file_path.stat().st_size
    print(f"File size: {file_size} bytes")

    # Read and show the content
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
        print(f"Content preview: {content[:50]}...")   # First 50 characters
else:
    print(f"File {file_path.name} doesn't exist")
    print("You might want to create it first!")


# Working with JSON Files (Storing Data)
# JSON files are great for storing structured data like dictionaries and lists. Think of them as a way to save pyton data to a file.

# Create some student data (like a mini database)
student_data = {
    "name": "Oyindamola",
    "age": 16,
    "courses": ["Python", "Data Science", "Web Development"],
    "grades": {"Python": "A", "Data Science": "B+", "Web Development": "A-"},
    "is_graduated": False
}

# Save the data to a JSON file
json_file = workspace / "student_data.json"
with open(json_file, "w", encoding="utf-8") as f:
    json.dump(student_data, f, indent=2)   # indent=2 makes it pretty and readable

print("Student data saved to JSON file!")

# Now read it back
with open(json_file, "r", encoding="utf-8") as f:
    loaded_data = json.load(f)

print("\nData read from JSON file:")
print(f"Student name: {loaded_data['name']}")
print(f"Age: {loaded_data['age']}")
print(f"Courses: {', '.join(loaded_data['courses'])}")
print(f"Python grade: {loaded_data['grades']['Python']}")