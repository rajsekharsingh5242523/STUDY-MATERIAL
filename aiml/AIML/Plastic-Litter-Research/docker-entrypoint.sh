#!/bin/bash
set -e

SOURCE_ANNOTATIONS="/workspace/datasets/data/annotations/annotations.json"
IMAGE_DIR="/workspace/taco-images"
TARGET_ANNOTATIONS="$IMAGE_DIR/annotations.json"

mkdir -p "$IMAGE_DIR"

if [ ! -f "$SOURCE_ANNOTATIONS" ]; then
    echo "ERROR: TACO annotations file not found."
    exit 1
fi

# Keep the volume's annotation file up to date
cp "$SOURCE_ANNOTATIONS" "$TARGET_ANNOTATIONS"

echo "Checking TACO images..."

python /workspace/datasets/download.py \
    --dataset_path "$TARGET_ANNOTATIONS"

echo "TACO image check completed."

exec "$@"