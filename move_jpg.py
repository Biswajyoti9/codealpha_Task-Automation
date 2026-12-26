import os
import shutil

print("JPG File Mover")
source = input("Folder to search (press Enter for current folder): ").strip() or "."

if not os.path.isdir(source):
    print("That folder does not exist.")
else:
    destination = os.path.join(source, "jpg_files")
    moved = 0

    for filename in os.listdir(source):
        path = os.path.join(source, filename)

        # Only handle files ending in .jpg or .jpeg (any capitalisation)
        if not os.path.isfile(path) or not filename.lower().endswith((".jpg", ".jpeg")):
            continue

        os.makedirs(destination, exist_ok=True)
        target = os.path.join(destination, filename)

        if os.path.exists(target):
            print(f"Skipped {filename}: already in jpg_files")
            continue

        try:
            shutil.move(path, target)
            print(f"Moved {filename}")
            moved += 1
        except OSError as error:
            print(f"Could not move {filename}: {error}")

    print(f"Done. {moved} file(s) moved.")
