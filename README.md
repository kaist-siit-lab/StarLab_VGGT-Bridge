# VGGT-Bridge: Beyond Sequential Pose Graphs via Coarse-Stride Skip Edges

**ACCV 2026** | [Paper (arXiv)](https://arxiv.org/abs/2610.06594)

![VGGT-Bridge](assets/teaser.jpg)

Prior methods connect only sequentially adjacent chunks, so per-frame errors accumulate along the chain into large-scale drift.
VGGT-Bridge inserts skip edges (pink arcs) that directly constrain non-adjacent chunks under the chunk-and-align pipeline.
On KITTI Odometry Seq. 08, these long-range constraints lower ATE RMSE to 47.1 m.

## Overview

VGGT-Bridge builds on [SwiftVGGT](https://github.com/Jho-Yonsei/SwiftVGGT).
It adds coarse-stride skip edges (strides 3 and 5) to the chunk pose graph,
and reverse-anchors the stride-3 chunks away from loop closures to counter the forward scale bias of chunk-and-align.

## Installation

```
conda create -y -n vggtbridge python=3.10.18
conda activate vggtbridge

pip install torch==2.3.1 torchvision==0.18.1 torchaudio==2.3.1 --index-url https://download.pytorch.org/whl/cu121
pip install -r requirements.txt

python setup.py install
```
If building `sim3solve` fails, `run.py` still works and falls back to the Python solver automatically.
To build it, use a CUDA toolkit (`nvcc`) that matches the CUDA version of the installed PyTorch (cu121). Eigen 3.4.0 is bundled under `thirdparty/`.


`run.py` requires a CUDA GPU. CPU inference is not supported.

Download the VGGT checkpoint.

```
mkdir -p ckpt
wget -P ckpt https://huggingface.co/facebook/VGGT_tracker_fixed/resolve/main/model_tracker_fixed_e20.pt
```

## Dataset layout

```
# KITTI Odometry 00-10
<kitti_root>/sequences/<seq>/image_2/*.png
<kitti_root>/poses/<seq>.txt

# Virtual KITTI 1.3.1, 5 scenes x 6 conditions
<vkitti_root>/<Scene>/<cond>/frames/rgb/Camera_0/*.jpg
<vkitti_root>/<Scene>/<cond>/poses_cam0_kitti_inv.txt   (camera-to-world, KITTI format)

# Waymo Open, front camera
<waymo_root>/<segment>/image_0/*.png
<waymo_root>/<segment>/poses_camera.txt   (camera-to-world, KITTI format)
```


## Reproducing the paper

All benchmarks share the settings in `scripts/common.sh`, which are also the defaults of `run.py`.
Before a benchmark, check that each ground-truth file matches its images with `python scripts/check_pose_file.py <gt_poses.txt> <image_dir>`.

```
bash scripts/run_kitti.sh  <kitti_root>  results/kitti
bash scripts/run_vkitti.sh <vkitti_root> results/vkitti
bash scripts/run_waymo.sh  <waymo_root>  results/waymo
```

Virtual KITTI does not ship `poses_cam0_kitti_inv.txt`. Convert the world-to-camera extrinsics of each scene and condition first.

```
python scripts/convert_vkitti_poses.py <vkitti_root>/<Scene>/<cond>/extrinsic.txt <vkitti_root>/<Scene>/<cond>/poses_cam0_kitti_inv.txt
```

## Outputs

Each run writes the following files to `--output_path`.

| File | Written when | Content |
|---|---|---|
| `camera_poses.txt` | always | Camera poses of all frames |
| `intrinsic.txt` | always | Camera intrinsics of all frames |
| `points_3d.ply` | `--save_points` | Aligned point cloud of all chunks |
| `result.txt` | `--gt_pose_path` | Translation ATE after Sim(3) alignment |
| `result_full.txt` | `--gt_pose_path` and `--full_ate` | Full-transformation ATE after Sim(3) alignment |
| `trajectory.png` | `--gt_pose_path` | Estimated (green) and ground-truth (gray dashed) trajectories in the x-z plane |

`camera_poses.txt` has one line per frame with a 3x4 C2W matrix flattened row-major (12 numbers, KITTI format).
`intrinsic.txt` has one line per frame in the form `fx fy cx cy`.

The same metrics can be computed from saved poses.


```
python scripts/eval_ate.py --gt <gt_poses.txt> --est results/kitti/00/camera_poses.txt [--full] [--rpe]
```

## Docker

To run in a container instead of a local environment:

```
docker build -t vggt-bridge .
docker run --gpus all -v <data_root>:/data -v $(pwd)/ckpt:/workspace/VGGT-Bridge/ckpt vggt-bridge \
  python run.py --image_dir /data/<image_dir> --output_path /data/<output_dir>
```

## Custom data

The defaults of `run.py` are the settings used in the paper.

```
python run.py --image_dir <image_dir> --output_path <output_dir> --save_points
```

To run the SwiftVGGT baseline, disable the skip edges with `--coarse_strides ''`.
To keep every coarse chunk forward-anchored, pass `--adaptive_strides ''`.
See the [parameter reference](docs/PARAMETERS.md) for all options of `run.py`.

## Acknowledgements

This work was supported by Institute of Information & Communications Technology Planning & Evaluation (IITP) grant funded by the Korea government (MSIT) (RS-2024-00439020, Developing Sustainable, Real-Time Generative AI for Multimodal Interaction, SW Starlab).

본 연구는 2024년도 정부(과학기술정보통신부)의 재원으로 정보통신기획평가원의 지원을 받아 수행된 연구임

(RS-2024-00439020, 지속가능한 실시간 멀티모달 인터렉티브 생성 AI 개발, SW컴퓨팅산업원천기술개발사업 (SW스타랩))

This repository is built upon [SwiftVGGT](https://github.com/Jho-Yonsei/SwiftVGGT) ([paper](https://arxiv.org/abs/2511.18290)), and also uses code from [VGGT-Long](https://github.com/DengKaiCQ/VGGT-Long) ([paper](https://arxiv.org/abs/2507.16443)), [VGGT](https://github.com/facebookresearch/vggt), and [FastVGGT](https://github.com/mystorm16/FastVGGT).
We thank the authors for releasing their code.

## Citation

If you find our work useful in your research, please consider citing:

```
@inproceedings{choi2026vggt,
  title={VGGT-Bridge: Beyond Sequential Pose Graphs via Coarse-Stride Skip Edges},
  author={Choi, Sungjae and Bae, Hanna and Baek, Sunghyun and Kim, Junmo},
  booktitle={Proceedings of the Asian Conference on Computer Vision},
  pages={677--694},
  year={2026}
}
```
