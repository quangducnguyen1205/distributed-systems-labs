#!/bin/bash
# Script to build and run the sync-lab Docker container

# Get the directory where this script is located
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Get the lab-sync root directory (parent of docker/)
LAB_ROOT="$(dirname "$SCRIPT_DIR")"

echo "=== Sync Lab Docker Environment ==="
echo "Lab root: $LAB_ROOT"
echo ""

# Build the Docker image
echo "Building Docker image 'sync-lab'..."
docker build -t sync-lab "$SCRIPT_DIR"

if [ $? -ne 0 ]; then
    echo "ERROR: Failed to build Docker image"
    exit 1
fi

echo ""
echo "Starting container with volume mount..."
echo "Your lab files are mounted at /work"
echo ""

# Run the container interactively with volume mount
docker run -it --rm \
    -v "$LAB_ROOT:/work" \
    -w /work \
    sync-lab

echo ""
echo "Container exited."
