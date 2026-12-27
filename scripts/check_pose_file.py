"""Check that a KITTI-format pose file matches an image folder.

Usage: python scripts/check_pose_file.py <gt_poses.txt> <image_dir>
"""
import sys
from pathlib import Path

pose_path, image_dir = Path(sys.argv[1]), Path(sys.argv[2])
lines = [line.split() for line in pose_path.read_text().splitlines() if line.strip()]
for i, values in enumerate(lines):
    if len(values) != 12:
        sys.exit(f"Line {i + 1} has {len(values)} numbers, expected 12 (3x4 KITTI format)")
    [float(v) for v in values]
images = [p for p in image_dir.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg")]
if len(lines) != len(images):
    sys.exit(f"{len(lines)} poses but {len(images)} images")
print(f"OK: {len(lines)} poses, {len(images)} images")
