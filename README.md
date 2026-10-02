# 3D Reconstruction of Isolated Objects using Neural Radiance Fields

<p align="center">
  <img src="result.gif" alt="Input video vs. reconstructed point cloud" width="800">
</p>

*Left: input video (drone footage). Right: reconstructed point cloud, rotated 360°.*

## Overview

This repository contains the code of my Bachelor thesis at Technische Hochschule Nürnberg Georg Simon Ohm: *"Creating a digital twin of a tree with Neural Radiance Fields"*.

It provides a pipeline that turns a single video of an object into an isolated 3D model: the object is separated from its background with SAM 3 segmentation masks, camera poses are estimated with COLMAP, and a NeRF is trained with Nerfstudio. The example in this repository is a tree, but the pipeline works for other single objects as well.

## Pipeline

```mermaid
flowchart LR
    A[Video] --> B[Frame extraction]
    B --> C[COLMAP<br/>camera poses]
    B --> D[SAM 3<br/>object masks]
    C --> E[Prepare data]
    D --> F[Add alpha channel<br/>RGBA images]
    E --> G[Train NeRF<br/>Nerfstudio]
    F --> G
    G --> H[Point cloud / render]
```

## Requirements

- Nerfstudio: https://docs.nerf.studio/index.html
- COLMAP: https://colmap.github.io/index.html

## Usage

| Step | Task | Script / tool |
|------|------|---------------|
| 1 | Extract frames from the video | `video_to_frames.py` |
| 2 | Estimate camera poses: run `colmap gui` and choose *Automatic reconstruction* | COLMAP |
| 3 | Convert the COLMAP output to the Nerfstudio data format | `process_colmap_data.py` |
| 4 | Create object masks with SAM 3 (you may need to change the text prompt in the script to detect your object) | `sam3_frame_object_detection.py` |
| 5 | Add the masks as alpha channel to the images | `merge_to_rgba.py` |
| 6 | Train the NeRF | `ns-train` (Nerfstudio) |

### Example training command

```bash
ns-train nerfacto \
    --experiment-name [NAME] \
    --pipeline.model.background-color random \
    --pipeline.datamanager.train-num-rays-per-batch 1024 \
    --pipeline.datamanager.images-on-gpu False \
    nerfstudio-data \
    --data [PATH_TO_DATA] \
    --train-split-fraction 1.0
```

If you have enough VRAM, you can increase `train-num-rays-per-batch` and set `images-on-gpu` to `True`.

### Viewing and exporting the result

While training, Nerfstudio starts a live viewer (the URL is printed in the terminal). After training you can export a point cloud, for example:

```bash
ns-export pointcloud --load-config outputs/[NAME]/nerfacto/[TIMESTAMP]/config.yml --output-dir exports/
```

## Limitations

- Thin branches and sparse areas of the crown are reconstructed only roughly. In the example, the top of the tree appears sparser and more transparent than in the video.
- A few stray points remain around the object and can be removed by outlier filtering.
- Mask quality depends on the SAM 3 prompt. Check the masks before training.

## Acknowledgements

This project builds on [Nerfstudio](https://docs.nerf.studio/index.html), [COLMAP](https://colmap.github.io/index.html) and SAM 3.

## Author

Fabian Honta-Jekel · [GitHub](https://github.com/Tscheggel)
