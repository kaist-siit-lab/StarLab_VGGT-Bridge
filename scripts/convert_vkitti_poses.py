"""Convert Virtual KITTI world-to-camera extrinsics to camera-to-world KITTI poses of Camera_0.

Usage: python scripts/convert_vkitti_poses.py <extrinsic.txt> <poses_cam0_kitti_inv.txt>
"""
import sys

import numpy as np

src, dst = sys.argv[1], sys.argv[2]
rows = [line.split() for line in open(src) if line.strip() and line.split()[0].isdigit()]
with open(dst, "w") as f:
    for r in rows:
        if len(r) == 18 and r[1] != "0":
            continue  # keep Camera_0 only
        c2w = np.linalg.inv(np.array(r[-16:], float).reshape(4, 4))
        f.write(" ".join(f"{x:.9f}" for x in c2w[:3].ravel()) + "\n")
