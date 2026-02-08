import argparse
from collections import Counter
from pathlib import Path
from typing import Dict, List

CATEGORIES: Dict[str, List[str]] = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx", ".ppt", ".pptx"],
    "videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv"],
    "audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
    "archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "code": [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".cs"],
}
DEFAULT_CATEGORY = "others"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Organize files by extension")
    parser.add_argument("--path", type=Path, default=Path.cwd(), help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without moving files")
    return parser.parse_args()


def get_category_for_file(file: Path) -> str:
    """Return the matching category for a file extension or a default bucket."""
    ext = file.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return DEFAULT_CATEGORY


def ensure_directory(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def get_unique_destination(base_dir: Path, filename: str) -> Path:
    """Build a non-conflicting destination path by appending a counter when needed."""
    candidate = base_dir / filename
    if not candidate.exists():
        return candidate

    stem = candidate.stem
    suffix = candidate.suffix
    counter = 1
    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = base_dir / new_name
        if not candidate.exists():
            return candidate
        counter += 1


def organize_folder(folder: Path, dry_run: bool = False) -> Counter:
    """Move files in a folder into category subfolders; return per-category counts."""
    category_counts: Counter = Counter()
    for entry in folder.iterdir():
        if not entry.is_file():
            continue
        category = get_category_for_file(entry)
        target_dir = folder / category
        ensure_directory(target_dir)
        destination = get_unique_destination(target_dir, entry.name)
        action = "MOVE" if not dry_run else "DRY"
        print(f"[{action}] {entry.name} -> {destination.relative_to(folder)}")
        if dry_run:
            category_counts[category] += 1
            continue
        try:
            entry.rename(destination)
            category_counts[category] += 1
        except OSError as exc:
            print(f"[WARN] Could not move {entry.name}: {exc}")
    return category_counts


def main() -> None:
    args = parse_args()
    folder = args.path
    if not folder.exists() or not folder.is_dir():
        raise SystemExit("Path does not exist or is not a directory")
    print(f"Organizing: {folder}")
    stats = organize_folder(folder, dry_run=args.dry_run)
    print("\nSummary:")
    if stats:
        for cat, count in sorted(stats.items()):
            print(f"- {cat}: {count}")
    else:
        print("- No files to move")


if __name__ == "__main__":
    main()
