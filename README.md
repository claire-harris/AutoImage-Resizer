# LumenResize
LumenResize is a solo tooling playbook that tidies up batches of visual assets before a release. The CLI scans a directory of images, reports their sizes, resizes on demand, and optionally applies watermarks so every piece lands at the right resolution for the next prototype or drop.

## Goals
1. Keep CLI flows simple for designers and devs alike.
2. Enable batch operations without locking into an entire photo pipeline.
3. Track work in small commits that mirror a hobbyist working in spare time.

## Next Milestones
* wireup CLI entrypoint with argument parsing and dry-run output
* introduce helpers for computing scaled dimensions and watermark positioning
* document workflow with example commands and notes on configuration files
