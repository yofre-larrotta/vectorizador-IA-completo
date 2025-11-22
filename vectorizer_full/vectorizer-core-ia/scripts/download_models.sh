#!/usr/bin/env bash
echo "This script should download SAM checkpoints and diffvg models."
echo "Place your checkpoints in models/ and accept licenses."
mkdir -p models
# Example (user must download manually due to license):
# wget -O models/sam_vit_h_4b8939.pth https://example.com/path/to/sam_vit_h_4b8939.pth
echo "Done. Place your model files in $(pwd)/models"
