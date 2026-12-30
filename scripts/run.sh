#!/usr/bin/env bash
# Install MarketPulse, check it, then start the dashboard.
set -euo pipefail

cd "$(dirname "$0")/.."

if [ ! -d .venv ]; then
    python3 -m venv .venv
fi

if [ -f .venv/bin/activate ]; then
    source .venv/bin/activate
else
    source .venv/Scripts/activate
fi

python -m pip install -q -r requirements.txt
python -m pytest -q
python -m src.app.main
