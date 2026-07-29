from pathlib import Path

from organizer import organize_downloads


def main():
    download_folder = Path("C:/Users/musap/Desktop/deneme1236")

    stats = organize_downloads(download_folder)

    print_summary(stats)


def print_summary(stats: dict):
    print("\n" + "=" * 35)
    print(" Smart File Organizer Summary")
    print("=" * 35)
    print(f"Total Files : {stats['total']}")
    print(f"Moved       : {stats['moved']}")
    print(f"Renamed     : {stats['renamed']}")
    print(f"Errors      : {stats['errors']}")
    print("=" * 35)


if __name__ == "__main__":
    main()