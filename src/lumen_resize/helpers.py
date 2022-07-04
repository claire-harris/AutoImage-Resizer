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


def apply_config(args, config):
    defaults = config.get("defaults", {})
    for key in ("width", "height", "suffix", "watermark"):
        if key in defaults:
            setattr(args, key, defaults[key])


def load_config(path):
    parser = _resolve_toml_loader()
    if parser is None:
        raise RuntimeError("TOML parser not available in this environment.")
    with open(path, "rb") as handle:
        return parser.load(handle)


def _resolve_toml_loader():
    try:
        import tomllib as toml_module
    except ModuleNotFoundError:
        try:
            import tomli as toml_module
        except ModuleNotFoundError:
            return None
    return toml_module


def build_output_path(source_path, suffix):
    base, ext = os.path.splitext(source_path)
    return f"{base}{suffix}{ext}"
