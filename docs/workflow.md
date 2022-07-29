# Workflow

1. Drop your original assets into `examples/raw`.
2. Run `python -m lumen_resize examples/raw --dry-run` first to inspect the planned jobs, then rerun without `--dry-run`.
3. Use `--config configs/default.toml` to override the default width, height, suffix, and watermark for a whole folder.
4. Scan output logs for the job summaries before you upload new copies so you know what gets pushed to the next release.

The CLI builds `ResizeJob` objects for each accepted file, and the helpers keep metadata about source size so you can extend reporting later.
