from pathlib import Path
import shutil


def copy_files_recursive(src, dest):
    try:
        for item in Path(src).iterdir():
            if item.is_dir():
                copy_files_recursive(item, dest)
            elif item.is_file():
                ext = item.suffix[1:] if item.suffix else "no_extension"
                target_dir = Path(dest) / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_dir / item.name)

    except PermissionError:
        print(f"Permission denied: {e}")
    except Exception as e:
        print(f"Error: {e}")


source = input("Paste the path to the folder you want to copy files from: ").strip()
destination = input("Paste the path to the folder you want to copy files into (or leave empty for 'dist'): ").strip()
if not destination:
    destination = "dist"
if Path(destination).resolve().is_relative_to(Path(source).resolve()):
    print("Destination cannot be inside source folder. Aborting.")
    exit()
Path(destination).mkdir(parents=True, exist_ok=True)

copy_files_recursive(source, destination)
print("files being copied succesfully to given folder")