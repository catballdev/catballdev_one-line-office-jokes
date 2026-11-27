#!/usr/bin/env python3
"""Entry script for the make.fun "One-Line Office Jokes" competition.

Reads the joke from line.txt and writes it to entry.txt in the output directory.
The output directory is determined by the MAKEFUN_OUTPUT_DIR environment variable,
defaulting to /output if not set.
"""
import os

from pathlib import Path

# Get the directory where this script is located
script_dir = Path(__file__).resolve().parent

# Read the joke from line.txt (UTF-8 encoded)
with open(script_dir / 'line.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Determine output directory from environment variable
# Default to /output if MAKEFUN_OUTPUT_DIR is not set
output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

# Create output directory if it doesn't exist
# exist_ok=True prevents errors if directory already exists
os.makedirs(output_dir, exist_ok=True)

# Build the full output path for entry.txt
output_path = os.path.join(output_dir, 'entry.txt')

# Write the joke content to entry.txt (UTF-8 encoded)
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(content)

# Set permissions to 0644 (readable by everyone, writable by owner)
os.chmod(output_path, 0o644)