import argparse
import os
import sys

from . import helpers
from .models import ResizeJob


def build_parser():
    parser = argparse.ArgumentParser(prog="lumen-resize", description="Batch resize and normalize asset folders.")
    parser.add_argument("path", help="Folder that holds original assets to inspect.")
    parser.add_argument("-W", "--watermark", help="Optional watermark text to overlay on generated files.")
    parser.add_argument("-w", "--width", type=int, default=1920, help="Target width for resized output.")
    parser.add_argument("-H", "--height", type=int, default=1080, help="Target height fallback when width-only is insufficient.")
    parser.add_argument("-n", "--dry-run", action="store_true", help="Describe the planned edits without writing files.")
    parser.add_argument("-s", "--suffix", default="_resized", help="Suffix to add to files to avoid collisions.")
    parser.add_argument("-c", "--config", help="TOML file that sets default sizing options.")
    parser.add_argument("-v", "--verbose", action="store_true", help="Print additional details during scanning.")
    return parser


def collect_job(path, args):
    media = helpers.scan_images(path)
    if args.verbose:
        print(f"{len(media)} candidate files found in {path}")
    jobs = []
    for entry in media:
        width, height = helpers.choose_target_size(entry, args.width, args.height)
        job = ResizeJob(
            source=entry,
            target=helpers.build_output_path(entry, args.suffix),
            width=width,
            height=height,
            metadata=helpers.gather_metadata(entry),
        )
        jobs.append(job)
    return jobs


def describe_jobs(jobs, dry_run=False):
    for job in jobs:
        line = job.describe()
        if dry_run:
            print(f"[dry run] {line}")
        else:
            print(line)


def main(argv=None):
    argv = argv or sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.config:
        config = helpers.load_config(args.config)
        helpers.apply_config(args, config)
    jobs = collect_job(args.path, args)
    describe_jobs(jobs, dry_run=args.dry_run)
