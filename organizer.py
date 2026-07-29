from pathlib import Path

from config import directory_mapping


def organize_downloads(download_folder: Path) -> dict:
    files = [item for item in download_folder.iterdir() if item.is_file()]

    stats = {
        "total": len(files),
        "moved": 0,
        "errors": 0,
        "renamed": 0,
    }

    for index, item in enumerate(files, start=1):

        log(f"[{index}/{stats['total']}] Moving {item.name}...")

        success, renamed = move_file(item)

        if success:
            stats["moved"] += 1

        else:
            stats["errors"] += 1

        if renamed:
            stats["renamed"] += 1

    return stats


def move_file(item: Path) -> tuple[bool, bool]:

    file_extension = item.suffix.lower()

    folder_name = directory_mapping.get(file_extension, "Others")

    destination_folder = item.parent / folder_name
    destination_folder.mkdir(exist_ok=True, parents=True)

    destination_path = destination_folder / item.name

    renamed = False

    if destination_path.exists():
        destination_path = generate_unique_name(destination_path)
        renamed = True

    try:
        item.rename(destination_path)
        log(f"✓ {item.name} -> {destination_folder.name}/")
        return True, renamed

    except OSError as e:
        log(f"✗ {item.name}: {e}")
        return False, renamed


def generate_unique_name(destination_path: Path) -> Path:

    counter = 1

    original_name = destination_path.stem
    extension = destination_path.suffix

    while destination_path.exists():
        destination_path = (
            destination_path.parent
            / f"{original_name}_{counter}{extension}"
        )
        counter += 1

    return destination_path


def log(message: str):
    print(message)