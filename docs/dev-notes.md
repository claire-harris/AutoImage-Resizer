# Development notes

- The script `scripts/verify-setup.sh` is a quick nudge to check the config sample before using the CLI.
- The CLI currently builds `ResizeJob` objects with metadata so future hooks can be audited.
- Tests under `tests/test_helpers.py` are smoke checks; run them locally via `pytest` when the runtime gets heavier.
- `docs/workflow.md` and `docs/roadmap.md` track the short-term and longer-term plans for the tool.
