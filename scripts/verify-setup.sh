#!/usr/bin/env bash
# quick helper to remind future self how to verify the environment
set -euo pipefail

if [[ ! -f configs/default.toml ]]; then
  echo "Missing configs/default.toml, copy the sample before running."
  exit 2
fi

echo "Config sample exists. Run python -m lumen_resize --help to continue."
