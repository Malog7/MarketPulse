#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "$0")/.."

echo "Checking code quality..."
python -m ruff check .

echo "Checking code formatting..."
python -m ruff format --check .

echo "Running unit tests..."
python -m pytest -q

echo "All checks passed successfully."