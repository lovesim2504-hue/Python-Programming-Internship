import os

# Path of the folder (change this to your folder path)
folder_path = "test_folder"

# Get list of files
files = os.listdir(folder_path)

# Counter
count = 1

for file_name in files:
    old_path = os.path.join(folder_path, file_name)

    # Skip directories
    if os.path.isfile(old_path):

        # Get file extension
        file_extension = os.path.splitext(file_name)[1]

        # New file name
        new_name = f"file_{count}{file_extension}"
        new_path = os.path.join(folder_path, new_name)

        # Rename file
        os.rename(old_path, new_path)

        print(f"Renamed: {file_name} → {new_name}")

        count += 1

print("All files renamed successfully ✅")
