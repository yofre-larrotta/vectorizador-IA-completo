# vectorizer-core-ia
Advanced IA pipeline skeleton to integrate SAM (Segment Anything) + DiffVG for production-grade vectorization.

**Important**: This project is a skeleton and requires a GPU with CUDA, PyTorch, and model checkpoints.

Example input included from your upload: /mnt/data/wd.svg

## Components
- scripts/download_models.sh -> download SAM and DiffVG checkpoints (placeholders)
- pipeline.py -> orchestrates SAM -> contour -> diffvg optimization -> export SVG
- requirements.txt -> minimal references (install PyTorch separately for CUDA)

## Quick notes
1. Install PyTorch with CUDA matching your GPU: https://pytorch.org/get-started/locally/
2. Run `bash scripts/download_models.sh` to fetch SAM weights (you must accept their license)
3. Run `python pipeline.py --input example_input.svg --output out.svg`
