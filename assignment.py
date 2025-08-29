filename = input("Enter the filename to read: ")

try:
    with open(filename, 'r') as infile:
        content = infile.read()
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: Could not read the file '{filename}'.")
else:
    modified_content = content.upper()  # Example modification
    new_filename = "modified_" + filename
    try:
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
        print(f"Modified content written to '{new_filename}'.")
    except IOError:
        print(f"Error: Could not write to the file '{new_filename}'.")