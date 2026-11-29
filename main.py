import os
import shutil
import sys

print("⚠️ Important Warning!")
print("This program will move files into different folders based on their file types. "
      "It may change the organization of files in your selected folder.")
print("Please make sure you enter the correct folder path and keep a backup of "
      "important files before proceeding in case of any error or data loss.")


while True:
    FOLDER_PATH = input(
        "\nPlease copy and paste the complete folder path where you want to organize your files:\n"
        "Example: C:\\Users\\YourName\\Downloads\n"
        "Enter folder path: "
    ).strip().strip('"')

    if os.path.isdir(FOLDER_PATH):
        confirmation = input("\nDo you want to continue? (yes/no): ").strip().lower()
        if confirmation != "yes":
            print("Operation cancelled. No files were moved.")
            sys.exit()
        break
    else:
        print("\nError: The folder path is invalid or does not exist.")
        print("Please try again using the correct folder path.\n")

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".tiff", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "Audio": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"],
    "Videos": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".webm"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"]
}

for folder in FILE_TYPES:
    folder_path = os.path.join(FOLDER_PATH, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

folder_items = os.listdir(FOLDER_PATH)
organized_count = 0
for file in folder_items:
    file_path = os.path.join(FOLDER_PATH, file)
    if os.path.isdir(file_path):
        continue

    file_extension = os.path.splitext(file)[1].lower()
    for folder,extension in FILE_TYPES.items():
        if file_extension in extension:
            destination_folder = os.path.join(FOLDER_PATH, folder)
            destination_path = os.path.join(destination_folder, file)

            if os.path.exists(destination_path):
                base_name, ext = os.path.splitext(file)
                counter = 1

                while os.path.exists(destination_path):
                    new_file_name = f"{base_name}_{counter}{ext}"
                    destination_path = os.path.join(destination_folder, new_file_name)
                    counter += 1

            shutil.move(file_path, destination_path)
            organized_count += 1
            break


if organized_count > 0:
    print(f"Successfully organized {organized_count} file(s) at {FOLDER_PATH}!")
else:
    print("No files needed organizing.")