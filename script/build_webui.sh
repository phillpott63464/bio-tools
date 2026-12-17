#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/.."
uv run marimo export html-wasm src/webui.py -o web_ui --mode run --force </dev/null
for module in elution growth; do
    uv run marimo export html-wasm "src/modules/$module/ui.py" -o "web_ui/$module" --mode run --force </dev/null
done
