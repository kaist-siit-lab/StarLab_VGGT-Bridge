# run.py parameters

The defaults are the settings used in the paper.

## Precision

There is no argument for the inference dtype. `run.py` selects it from the GPU and prints it at startup:
bfloat16 on GPUs with compute capability 8.0 or higher (Ampere and newer), and float16 on older GPUs.

## Input and output

| Argument | Default | Description |
|---|---|---|
| `--image_dir` | required | Image directory containing images |
| `--gt_pose_path` | none | KITTI-format ground-truth poses. Enables `result.txt` and `trajectory.png` |
| `--ckpt` | `./ckpt/model_tracker_fixed_e20.pt` | VGGT checkpoint |
| `--output_path` | required | Output directory |
| `--save_points` | off | Also write `points_3d.ply` |
| `--full_ate` | off | Also report the full-transformation ATE (`result_full.txt`) |

## Temporal chunks

| Argument | Default | Description |
|---|---|---|
| `--chunk_size` | 75 | Frames per fine chunk |
| `--overlap_size` | 30 | Overlapping frames between adjacent fine chunks |
| `--coarse_chunk_size_s3` | 0 | Coarse chunk size for stride 3 (0 = scale from fine) |
| `--coarse_overlap_size_s3` | 0 | Coarse overlap for stride 3 |
| `--coarse_chunk_size_s5` | 0 | Coarse chunk size for stride 5 |
| `--coarse_overlap_size_s5` | 0 | Coarse overlap for stride 5 |

## Skip edges

| Argument | Default | Description |
|---|---|---|
| `--coarse_strides` | `3,5` | Comma-separated coarse strides whose chunks form the skip edges. Pass `''` to disable skip edges (SwiftVGGT baseline) |
| `--skip_edge_weight` | 0.3 | Base weight of skip edges in the pose graph |
| `--skip_edge_min_points` | 20000 | A skip edge with n correspondences gets weight × min(1, n / this value) |
| `--skip_edge_depth_relax` | 0.05 | Depth tolerance for skip-edge correspondences |
| `--skip_edge_min_gap` | 2 | Minimum chunk gap of a skip edge |

## Reverse anchoring

| Argument | Default | Description |
|---|---|---|
| `--reverse_strides` | `''` | Comma-separated coarse strides whose chunks are all reverse-anchored |
| `--adaptive_strides` | `3` | Coarse strides whose direction is set per chunk by the loop-aware policy. Pass `''` to keep every coarse chunk forward |
| `--loop_density_threshold` | 0.7 | A coarse chunk is reverse-anchored when its mean loop density is below this threshold |
| `--loop_density_window` | 60 | Half-window (in frames) for the per-frame loop density |

## Pose graph

| Argument | Default | Description |
|---|---|---|
| `--robust_kernel` | `cauchy` | Robust kernel: `none`, `huber` or `cauchy` |
| `--robust_delta` | 2.0 | Scale of the robust kernel |
| `--loop_max_iteration` | 1000 | Maximum iterations of the pose graph optimization |
| `--loop_lambda_init` | 1e-6 | Initial damping of the optimization |

## Loop detection

| Argument | Default | Description |
|---|---|---|
| `--topk` | 8 | Most similar frames matched per frame |
| `--similarity_threshold` | 0.98 | Minimum descriptor cosine similarity of a loop |
| `--neighbor_threshold` | 100 | Minimum frame distance of a loop |
| `--loop_half_window` | 10 | Frames on each side of a loop site in loop-centric VGGT (~2 × half_window per site) |
| `--pooling_batch_size` | 64 | Batch size of descriptor pooling |
| `--pca_out_dim` | 512 | Descriptor dimension after PCA |
| `--pca_remove_first_n` | 1 | Leading PCA components removed |
| `--signed_power_beta` | 0.5 | Exponent of the signed power normalization |

## Overlap alignment and point cloud

| Argument | Default | Description |
|---|---|---|
| `--depth_diff_threshold` | 0.2 | Maximum relative depth difference of an alignment correspondence |
| `--conf_threshold` | 0.5 | A point is used for alignment when its confidence is above this × the mean confidence in both chunks |
| `--point_conf_threshold` | 0.75 | Confidence filter for `points_3d.ply` |
| `--sampling_ratio` | 0.15 | Subsampling ratio for `points_3d.ply` |
