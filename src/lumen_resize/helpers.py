import os


def scan_images(folder):
    candidates = []
    for root, _, files in os.walk(folder):
        for name in files:
            if name.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".gif")):
                candidates.append(os.path.join(root, name))
    return candidates


def gather_metadata(path):
    try:
        stat = os.stat(path)
    except FileNotFoundError:
        return {}
    return {"size_bytes": stat.st_size, "modified": stat.st_mtime}


def choose_target_size(source_path, width, height):
    # Placeholder logic for now, just records the requested size tuple.
    return (width, height)


def build_output_path(source_path, suffix):
    base, ext = os.path.splitext(source_path)
    return f"{base}{suffix}{ext}"
