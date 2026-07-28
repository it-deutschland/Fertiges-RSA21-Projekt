#!/usr/bin/env bash
# build_zip.sh - create a ZIP of the complete package
# Usage: ./scripts/build_zip.sh output.zip
set -e
out="$1"
if [ -z "$out" ]; then
  echo "Usage: $0 output.zip"
  exit 1
fi
zip -r "$out" . -x ".git/*" "*.pyc" "__pycache__/*"
echo "Created $out"
