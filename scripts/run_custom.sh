#!/usr/bin/env bash
# Run VGGT-Bridge on your own image folder with the paper's settings.
# Usage: bash scripts/run_custom.sh <image_dir> <output_dir>
set -euo pipefail
cd "$(dirname "$0")/.."
source scripts/common.sh
python run.py --image_dir "$1" --output_path "$2" --ckpt $CKPT --save_points $BRIDGE_ARGS
