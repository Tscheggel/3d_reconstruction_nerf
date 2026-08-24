# BA Honta-Jekel

## Name
3D-Reconstruction of isolated Objects using Neural Radiance Fields 

## Installation
To use this project as intended, you need to install following software:
- Nerfstudio: https://docs.nerf.studio/index.html
- COLMAP: https://colmap.github.io/index.html

## Usage
1. Frame Extraction: video_to_frames.py
2. COLMAP: use the command from COLMAP for the UI: "colmap gui" and use automatic reconstruction
3. Prepare Data: process_colmap_data.py
4. Create Masks: sam3_frame_object_detection.py (maybe you need to change the prompt in this file to detect your object properly)
5. Add Alpha Channel to images using the masks: merge_to_rgba.py
6. Start training your NeRF-Model using nerfstudio. 

### Example Command to start Training
ns-train nerfacto \
            --experiment-name [NAME] \
            --pipeline.model.background-color random \
            --pipeline.datamanager.train-num-rays-per-batch 1024 \
            --pipeline.datamanager.images-on-gpu False \
            nerfstudio-data \
            --data [PATH_TO_DATA] \
            --train-split-fraction 1.0

You can change the values for train-num-rays-per-batch and images-on-gpu if you have enough VRAM. 