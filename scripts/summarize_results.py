"""Collect ATE RMSE from <results>/*/result.txt into a table.

Usage: python scripts/summarize_results.py <results_dir>
"""
import re
from collections import defaultdict
import sys
from pathlib import Path

root = Path(sys.argv[1])
rows = []
for path in sorted(root.glob("*/result.txt")):
    match = re.search(r"rmse\s+([0-9.]+)", path.read_text())
    if match:
        rows.append((path.parent.name, float(match.group(1))))
for name, ate in rows:
    print(f"{name}\t{ate:.3f}")

# Virtual KITTI: average over the conditions of each scene (<Scene>_<cond>).
groups = defaultdict(list)
for name, ate in rows:
    if name.startswith("Scene") and "_" in name:
        groups[name.split("_")[0]].append(ate)
for scene, values in sorted(groups.items()):
    print(f"{scene} (mean of {len(values)})\t{sum(values) / len(values):.3f}")
