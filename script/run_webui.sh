#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")/.."
./script/build_webui.sh
uv run python -m http.server "${PORT:-8000}" --bind 127.0.0.1 --directory web_ui </dev/null
