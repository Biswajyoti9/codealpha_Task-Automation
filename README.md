# codealpha_Task-Automation

A simple Python task automation project that organizes JPG and JPEG images into a dedicated folder.

## Features

- Prompts for a folder to scan (defaults to the current folder).
- Finds files with `.jpg` and `.jpeg` extensions, regardless of letter case.
- Creates a `jpg_files` subfolder when needed.
- Moves matching images into that folder.
- Skips files when a file with the same name already exists in the destination.
- Reports successful moves and file-operation errors.

## Requirements

- Python 3.x
- No third-party packages required (uses Python standard-library modules `os` and `shutil`).

## How to Run

Run this command in a terminal:

```bash
python move_jpg.py
```

Enter the folder path when prompted, or press Enter to use the current folder.

**Tip:** Test the script on a folder containing copies of your images first. The script moves files from the source folder into `jpg_files`; it does not make copies.

## Project Structure

```text
codealpha_Task-Automation/
├── move_jpg.py
└── README.md
```

## Author

[Biswajyoti9](https://github.com/Biswajyoti9)
