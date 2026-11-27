import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    'Images': {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.svg'},
    'Documents': {'.pdf', '.doc', '.docx', '.txt', '.md', '.xls', '.xlsx', '.ppt', '.pptx'},
    'Videos': {'.mp4', '.mov', '.avi', '.mkv', '.webm'},
    'Audio': {'.mp3', '.wav', '.flac', '.aac', '.ogg'},
    'Archives': {'.zip', '.rar', '.7z', '.tar', '.gz'},
    'Code': {'.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.html', '.css', '.json', '.yaml', '.yml'},
}

def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    i = 1
    while True:
        candidate = path.with_name(f'{path.stem}_{i}{path.suffix}')
        if not candidate.exists():
            return candidate
        i += 1

def category_for(file: Path) -> str:
    suffix = file.suffix.lower()
    for name, exts in CATEGORIES.items():
        if suffix in exts:
            return name
    return 'Others'

def organize(root: Path, dry_run: bool = False) -> None:
    moved = 0
    for item in root.iterdir():
        if item.is_dir() or item.name.startswith('.'):
            continue
        target_dir = root / category_for(item)
        target = unique_path(target_dir / item.name)
        action = 'DRY' if dry_run else 'MOVE'
        print(f'[{action}] {item.name} -> {target.relative_to(root)}')
        if not dry_run:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        moved += 1
    print(f'Done. {moved} item(s) processed.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Organize files by extension.')
    parser.add_argument('path', nargs='?', default='.', help='Folder to organize')
    parser.add_argument('--dry-run', action='store_true', help='Preview only')
    args = parser.parse_args()
    organize(Path(args.path).expanduser().resolve(), args.dry_run)
