
# 📂 Python File Organizer

A simple and efficient Python automation tool that organizes files into separate folders based on their file extensions. Keep your Downloads folder or any other directory clean, organized, and easy to navigate.

## ✨ Features

- **Automatic File Sorting:** Organizes files according to their extensions.
- **Category-Based Folders:** Creates separate folders for different file types.
- **Duplicate File Protection:** Renames files when a file with the same name already exists in the destination folder.
- **Custom Directory Support:** Allows users to choose any existing folder on their computer.
- **Interactive Confirmation:** Asks for user confirmation before moving files.
- **Safe Folder Handling:** Skips directories and processes files only.
- **Organized Results:** Displays the total number of files successfully organized.

## 🗂️ Supported File Types

The organizer currently supports the following categories:

| Category | Supported Extensions |
|---|---|
| Images | `.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.webp`, `.tiff`, `.svg` |
| Documents | `.pdf`, `.doc`, `.docx`, `.txt`, `.xls`, `.xlsx`, `.ppt`, `.pptx`, |
| Audio | `.mp3`, `.wav`, `.aac`, `.flac`, `.ogg`, `.m4a` |
| Videos | `.mp4`, `.avi`, `.mov`, `.wmv`, `.flv`, `.webm` |
| Archives | `.zip`, `.rar`, `.7z`, `.tar`, `.gz` |

Files with unsupported extensions are left in their original location.

## 🛠️ Technologies Used

- **Python 3**
- `os` — File and directory management
- `shutil` — Moving files between directories
- `sys` — Exiting the program when the operation is cancelled

All required modules are part of Python's standard library. No additional packages are needed.

## 📋 Requirements

- Python 3.8 or later recommended.
- A folder containing files you want to organize.
- Permission to access and move files in the selected directory.


## 💻 How to Use

1. Run the Python script.
2. Read the warning displayed in the terminal.
3. Enter the complete path of the folder you want to organize.
4. Confirm the operation by typing `yes`.
5. The program automatically creates the required category folders.
6. Supported files are moved into their corresponding folders.
7. The terminal displays the number of files organized.

### Example

Enter a folder path:

```text
C:\Users\YourName\Downloads
```

Confirm the operation:

```text
Do you want to continue? (yes/no): yes
```

Example success message:

```text
Successfully organized 15 file(s) at C:\Users\YourName\Downloads!
```

*The number of files shown above is an example. Actual results depend on the files in your selected folder.*

## 📁 Example Folder Structure

### Before Organizing

```text
Downloads/
├── photo.jpg
├── report.pdf
├── song.mp3
├── video.mp4
├── backup.zip
└── notes.txt
```

### After Organizing

```text
Downloads/
├── Images/
│   └── photo.jpg
├── Documents/
│   ├── report.pdf
│   └── notes.txt
├── Audio/
│   └── song.mp3
├── Videos/
│   └── video.mp4
└── Archives/
    └── backup.zip
```

The example illustrates the expected structure when the destination folders do not already contain conflicting filenames.

## 🔄 Duplicate File Handling

If a destination folder already contains a file with the same name, the program assigns a numbered suffix to the incoming file instead of overwriting the existing file.

For example:

```text
report.pdf
report_1.pdf
report_2.pdf
```

This helps prevent accidental overwriting of files during the organization process.

## ⚠️ Important Notes

- **Back up important files** before running the program.
- The program moves files rather than copying them.
- Files are moved immediately after the user confirms the operation.
- The program skips directories and leaves unsupported file types untouched.
- Existing destination folders with the category names are reused.
- The current implementation does not provide an automatic undo feature.
- Review the selected folder path carefully before confirming.

## 👨‍💻 Author

**Aadi Rathod**

---
